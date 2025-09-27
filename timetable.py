# timetable_scheduler.py
import json, itertools, os, math
from collections import defaultdict, Counter
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional
try:
    import pandas as pd
except ImportError:
    pd = None

# ========== Data models ==========
@dataclass(frozen=True)
class ClassRoom:
    id: str
    name: str
    is_lab: bool
    capacity: int

@dataclass(frozen=True)
class SchoolClass:
    id: str
    name: str

@dataclass(frozen=True)
class Subject:
    id: str
    name: str
    class_id: str
    periods_per_week: int
    is_lab: bool
    priority: int  # 1..5

@dataclass(frozen=True)
class Teacher:
    id: str
    name: str
    qualified_subject_ids: Tuple[str, ...]
    availability: Tuple[Tuple[str, int], ...]  # (day, slot) 1-based slots

# ========== Helpers ==========
def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def index_by(items, key):
    return {getattr(x, key): x for x in items}

def to_tuple_list(lst):
    return tuple(tuple(x) for x in lst)

# ========== Constraint Engine ==========
class ConstraintEngine:
    def __init__(self, days, slots_per_day, teacher_max_per_day, hard, soft):
        self.days = days
        self.slots_per_day = slots_per_day
        self.teacher_max_per_day = teacher_max_per_day
        self.hard = hard or {}
        self.soft = soft or {}

    def slot_keys(self):
        for d in self.days:
            for s in range(1, self.slots_per_day+1):
                yield (d, s)

    # --- hard checks ---
    def check_lab_room(self, subject: Subject, room: ClassRoom) -> bool:
        return (not subject.is_lab) or room.is_lab

    def check_teacher_availability(self, teacher: Teacher, day: str, slot: int) -> bool:
        return (day, slot) in teacher.availability

    def check_teacher_load_day(self, schedule, teacher_id: str, day: str) -> bool:
        count = 0
        for (c_id, d, s), (sub_id, t_id, r_id) in schedule.items():
            if d == day and t_id == teacher_id:
                count += 1
        return count <= self.teacher_max_per_day

    def check_no_first_slot_for_labs(self, subject: Subject, slot: int) -> bool:
        if not self.hard.get("no_first_slot_for_labs"): return True
        if subject.is_lab and slot == 1:
            return False
        return True

    # --- conflict checks ---
    def teacher_busy(self, schedule, teacher_id: str, day: str, slot: int) -> bool:
        for (_, d, s), (_, t_id, _) in schedule.items():
            if d == day and s == slot and t_id == teacher_id:
                return True
        return False

    def room_busy(self, schedule, room_id: str, day: str, slot: int) -> bool:
        for (_, d, s), (_, _, r_id) in schedule.items():
            if d == day and s == slot and r_id == room_id:
                return True
        return False

    def class_busy(self, schedule, class_id: str, day: str, slot: int) -> bool:
        return (class_id, day, slot) in schedule

    # --- soft preferences scoring (lower is better) ---
    def penalty(self, subject: Subject, teacher: Teacher, room: ClassRoom, day: str, slot: int) -> int:
        p = 0
        # Prefer teacher preferred slots
        pref = self.soft.get("teacher_pref", {}).get(teacher.id, [])
        pref = set((d, int(s)) for d, s in pref)
        if pref and (day, slot) not in pref:
            p += 1

        # Avoid last slot for theory
        if self.soft.get("avoid_last_slot_for_theory") and not subject.is_lab:
            if slot == self.slots_per_day:
                p += 1

        # Weight by subject priority (higher priority -> penalize deviations a bit more)
        if p > 0:
            p += max(0, subject.priority - 3)  # +0..+2

        return p

# ========== Scheduler ==========
class Scheduler:
    def __init__(self, classes: List[SchoolClass], subjects: List[Subject],
                 teachers: List[Teacher], rooms: List[ClassRoom],
                 engine: ConstraintEngine):
        self.classes = classes
        self.subjects = subjects
        self.teachers = teachers
        self.rooms = rooms
        self.engine = engine

        self.classes_by_id = index_by(classes, "id")
        self.subjects_by_id = index_by(subjects, "id")
        self.teachers_by_id = index_by(teachers, "id")
        self.rooms_by_id = index_by(rooms, "id")

        # Required counts per (class, subject)
        self.requirements = Counter()
        for sub in subjects:
            self.requirements[(sub.class_id, sub.id)] += sub.periods_per_week

        # Precompute feasible triples (subject, teacher, room) for speed
        self.feasible: Dict[str, List[Tuple[str, str]]] = defaultdict(list)  # subject -> [(teacher_id, room_id)]
        for sub in subjects:
            for t in teachers:
                if sub.id in t.qualified_subject_ids:
                    for r in rooms:
                        if engine.check_lab_room(sub, r):
                            self.feasible[sub.id].append((t.id, r.id))

        # Variable order (class, day, slot) repeated according to total periods needed for that class
        self.variables = []
        for c in self.classes:
            total_needed = sum(s.periods_per_week for s in subjects if s.class_id == c.id)
            # Spread evenly across the grid
            slots = list(self.engine.slot_keys())
            # pick earliest 'total_needed' positions for variable placeholders
            for i in range(total_needed):
                d, s = slots[i % len(slots)]
                self.variables.append((c.id, d, s))

        # Remaining demand tracker
        self.remaining = Counter(self.requirements)

    def unassigned_positions(self, schedule):
        return [v for v in self.variables if v not in schedule]

    def domain_for(self, class_id: str, day: str, slot: int) -> List[Tuple[str,str,str]]:
        """
        Return domain choices as tuples (subject_id, teacher_id, room_id)
        Only subjects belonging to class_id, and teachers/rooms feasible.
        """
        # subjects still needing hours for this class
        need_subjects = [sub for sub in self.subjects if sub.class_id == class_id and self.remaining[(class_id, sub.id)] > 0]
        # Prefer labs & high priority first
        need_subjects.sort(key=lambda s: (not s.is_lab, -s.priority, -self.remaining[(class_id, s.id)]))
        domain = []
        for sub in need_subjects:
            # hard constraint: lab not first slot (if enabled)
            if not self.engine.check_no_first_slot_for_labs(sub, slot):
                continue
            for (t_id, r_id) in self.feasible[sub.id]:
                t = self.teachers_by_id[t_id]
                if not self.engine.check_teacher_availability(t, day, slot):
                    continue
                domain.append((sub.id, t_id, r_id))
        # Heuristic: sort by current penalty (soft preferences)
        domain.sort(key=lambda triple: self.engine.penalty(
            self.subjects_by_id[triple[0]],
            self.teachers_by_id[triple[1]],
            self.rooms_by_id[triple[2]], day, slot
        ))
        return domain

    def is_consistent(self, schedule, class_id, day, slot, sub_id, t_id, r_id) -> bool:
        # Class clash
        if self.engine.class_busy(schedule, class_id, day, slot):
            return False
        # Teacher clash
        if self.engine.teacher_busy(schedule, t_id, day, slot):
            return False
        # Room clash
        if self.engine.room_busy(schedule, r_id, day, slot):
            return False
        # Teacher daily load
        if not self.engine.check_teacher_load_day(schedule, t_id, day):
            return False
        return True

    def choose_var(self, schedule) -> Optional[Tuple[str,str,int]]:
        """MRV + Degree heuristic: pick unassigned with smallest domain."""
        candidates = self.unassigned_positions(schedule)
        if not candidates:
            return None
        scored = []
        for (c_id, d, s) in candidates:
            dom = self.domain_for(c_id, d, s)
            scored.append((len(dom), -(s==1), c_id, d, s))
        # Fewest domain options first; prefer earlier slots
        scored.sort()
        _, _, c_id, d, s = scored[0]
        return (c_id, d, s)

    def backtrack(self, schedule, best_solution) -> Optional[Dict]:
        if len(schedule) == len(self.variables):
            return schedule

        var = self.choose_var(schedule)
        if var is None:
            return schedule
        c_id, day, slot = var

        for (sub_id, t_id, r_id) in self.domain_for(c_id, day, slot):
            if not self.is_consistent(schedule, c_id, day, slot, sub_id, t_id, r_id):
                continue

            # Tentatively assign
            schedule[(c_id, day, slot)] = (sub_id, t_id, r_id)
            self.remaining[(c_id, sub_id)] -= 1

            # Prune: if any subject becomes negative, backtrack
            if self.remaining[(c_id, sub_id)] < 0:
                self.remaining[(c_id, sub_id)] += 1
                del schedule[(c_id, day, slot)]
                continue

            # Continue
            result = self.backtrack(schedule, best_solution)
            if result is not None:
                return result

            # Undo
            self.remaining[(c_id, sub_id)] += 1
            del schedule[(c_id, day, slot)]

        return None

    def solve(self):
        schedule = {}
        solution = self.backtrack(schedule, None)
        if solution is None:
            raise RuntimeError("No feasible timetable found. Try relaxing constraints or increasing slots.")
        return solution

# ========== Export ==========
def export_excel(schedule, classes_by_id, subjects_by_id, teachers_by_id, days, slots_per_day, path="timetable.xlsx"):
    if pd is None:
        print("pandas not installed; skipping Excel export.")
        return None
    # Build per-class dataframe
    with pd.ExcelWriter(path, engine="xlsxwriter") as writer:
        for c_id, cls in classes_by_id.items():
            rows = []
            for d in days:
                row = []
                for s in range(1, slots_per_day+1):
                    key = (c_id, d, s)
                    if key in schedule:
                        sub_id, t_id, r_id = schedule[key]
                        cell = f"{subjects_by_id[sub_id].name}\n{teachers_by_id[t_id].name}\nRoom:{r_id}"
                    else:
                        cell = ""
                    row.append(cell)
                rows.append(row)
            df = pd.DataFrame(rows, index=days, columns=[f"P{s}" for s in range(1, slots_per_day+1)])
            df.to_excel(writer, sheet_name=cls.name)
    return path

def export_pdf(schedule, classes_by_id, subjects_by_id, teachers_by_id, days, slots_per_day, path="timetable.pdf"):
    try:
        from reportlab.lib.pagesizes import A4, landscape
        from reportlab.pdfgen import canvas
        from reportlab.lib.units import cm
    except Exception:
        print("reportlab not installed; skipping PDF export.")
        return None

    c = canvas.Canvas(path, pagesize=landscape(A4))
    width, height = landscape(A4)
    margin = 1*cm
    cell_w = (width - 2*margin) / (slots_per_day + 1)
    cell_h = (height - 2*margin) / (len(days) + 2)

    for c_id, cls in classes_by_id.items():
        c.setFont("Helvetica-Bold", 16)
        c.drawString(margin, height - margin, f"Timetable - {cls.name}")

        # Header
        c.setFont("Helvetica-Bold", 10)
        for s in range(1, slots_per_day+1):
            c.drawString(margin + s*cell_w + 5, height - margin - cell_h, f"P{s}")

        # Cells
        c.setFont("Helvetica", 8)
        for i, d in enumerate(days):
            c.drawString(margin + 5, height - margin - (i+2)*cell_h + cell_h/2, d)
            for s in range(1, slots_per_day+1):
                x = margin + s*cell_w
                y = height - margin - (i+2)*cell_h
                key = (c_id, d, s)
                text = ""
                if key in schedule:
                    sub_id, t_id, r_id = schedule[key]
                    text = f"{subjects_by_id[sub_id].name}\n{teachers_by_id[t_id].name}\nRoom:{r_id}"
                # draw box
                c.rect(x, y, cell_w, cell_h)
                # text
                for j, line in enumerate(text.split("\n")):
                    c.drawString(x+3, y+cell_h-12-10*j, line)

        c.showPage()
    c.save()
    return path

# ========== CLI runner ==========
def read_data_folder(folder="data"):
    cfg = load_json(os.path.join(folder, "config.json"))
    days = cfg["days"]
    slots_per_day = int(cfg["slots_per_day"])
    teacher_max_per_day = int(cfg.get("teacher_max_per_day", 4))
    hard = cfg.get("hard_constraints", {})
    soft = cfg.get("soft_preferences", {})

    classes = [SchoolClass(**d) for d in load_json(os.path.join(folder, "classes.json"))]
    rooms = [ClassRoom(**d) for d in load_json(os.path.join(folder, "rooms.json"))]
    subjects = [Subject(**d) for d in load_json(os.path.join(folder, "subjects.json"))]
    teachers_raw = load_json(os.path.join(folder, "teachers.json"))
    teachers = []
    for t in teachers_raw:
        teachers.append(Teacher(
            id=t["id"],
            name=t["name"],
            qualified_subject_ids=tuple(t["qualified_subject_ids"]),
            availability=to_tuple_list(t["availability"])
        ))

    engine = ConstraintEngine(days, slots_per_day, teacher_max_per_day, hard, soft)
    return classes, subjects, teachers, rooms, engine

def build_and_export(folder="data", out_xlsx="timetable.xlsx", out_pdf="timetable.pdf"):
    classes, subjects, teachers, rooms, engine = read_data_folder(folder)
    scheduler = Scheduler(classes, subjects, teachers, rooms, engine)
    solution = scheduler.solve()

    classes_by_id = index_by(classes, "id")
    subjects_by_id = index_by(subjects, "id")
    teachers_by_id = index_by(teachers, "id")

    xlsx_path = export_excel(solution, classes_by_id, subjects_by_id, teachers_by_id,
                             engine.days, engine.slots_per_day, out_xlsx)
    pdf_path = export_pdf(solution, classes_by_id, subjects_by_id, teachers_by_id,
                          engine.days, engine.slots_per_day, out_pdf)
    print("Done.")
    if xlsx_path: print("Excel:", xlsx_path)
    if pdf_path: print("PDF:", pdf_path)

if __name__ == "__main__":
    # Run: python timetable_scheduler.py
    build_and_export()
