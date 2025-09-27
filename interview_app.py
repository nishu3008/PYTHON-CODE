import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import random

# Expanded Questions Database
questions_db = [
    # Python
    {"topic": "Python", "question": "What is the difference between a list and a tuple?", "answer": "Lists are mutable, tuples are immutable."},
    {"topic": "Python", "question": "What are Python decorators?", "answer": "Decorators are functions that modify the functionality of another function without changing its code."},
    {"topic": "Python", "question": "What is PEP 8?", "answer": "PEP 8 is the style guide for Python code."},
    {"topic": "Python", "question": "What is the difference between shallow copy and deep copy?", "answer": "Shallow copy copies references, deep copy copies objects recursively."},

    # OOP
    {"topic": "OOP", "question": "What is inheritance in OOP?", "answer": "Inheritance allows a class to acquire properties and methods of another class."},
    {"topic": "OOP", "question": "What is polymorphism?", "answer": "Polymorphism allows functions or methods to process objects differently based on their data type or class."},
    {"topic": "OOP", "question": "What is encapsulation?", "answer": "Encapsulation is the bundling of data and methods that operate on that data into a single unit."},

    # DSA
    {"topic": "DSA", "question": "What is a stack and how does it work?", "answer": "A stack is a linear data structure that works on LIFO principle (Last In First Out)."},
    {"topic": "DSA", "question": "What is the time complexity of binary search?", "answer": "O(log n)."},
    {"topic": "DSA", "question": "What is a queue?", "answer": "A queue is a linear data structure that works on FIFO principle (First In First Out)."},

    # DBMS
    {"topic": "DBMS", "question": "What is normalization?", "answer": "Normalization is the process of organizing data to reduce redundancy."},
    {"topic": "DBMS", "question": "What is the difference between primary key and foreign key?", "answer": "Primary key uniquely identifies a record, foreign key refers to a primary key in another table."},

    # OS
    {"topic": "OS", "question": "What is a deadlock?", "answer": "Deadlock is a situation where processes wait indefinitely for resources held by each other."},
    {"topic": "OS", "question": "What is the difference between process and thread?", "answer": "A process is an independent program, a thread is a lightweight process within a process."}
]

# Main Application Class
class InterviewApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Interview Q&A App")
        self.root.geometry("700x500")
        self.root.config(bg="white")

        # Dropdown for topics
        self.topics = sorted(set(q["topic"] for q in questions_db))
        self.selected_topic = tk.StringVar(value=self.topics[0])

        tk.Label(root, text="Select Topic:", font=("Arial", 12), bg="white").pack(pady=10)
        ttk.Combobox(root, textvariable=self.selected_topic, values=self.topics, state="readonly").pack()

        # Buttons
        btn_frame = tk.Frame(root, bg="white")
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Show Questions", command=self.show_questions,
                  bg="#4CAF50", fg="white", width=15).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Start Quiz", command=self.start_quiz,
                  bg="#2196F3", fg="white", width=15).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Clear Output", command=self.clear_output,
                  bg="#f44336", fg="white", width=15).grid(row=0, column=2, padx=5)

        # Search
        search_frame = tk.Frame(root, bg="white")
        search_frame.pack(pady=5)
        tk.Label(search_frame, text="Search Question:", bg="white").pack(side="left", padx=5)
        self.search_var = tk.StringVar()
        tk.Entry(search_frame, textvariable=self.search_var, width=30).pack(side="left")
        tk.Button(search_frame, text="Search", command=self.search_question,
                  bg="#9C27B0", fg="white").pack(side="left", padx=5)

        # Text area
        self.output = tk.Text(root, height=15, wrap="word", font=("Arial", 10))
        self.output.pack(padx=20, pady=10, fill="both", expand=True)

    def show_questions(self):
        topic = self.selected_topic.get()
        filtered = [q for q in questions_db if q["topic"] == topic]
        self.output.delete("1.0", tk.END)
        for i, q in enumerate(filtered, 1):
            self.output.insert(tk.END, f"Q{i}: {q['question']}\n")
            self.output.insert(tk.END, f"A{i}: {q['answer']}\n\n")

    def start_quiz(self):
        topic = self.selected_topic.get()
        self.quiz_questions = [q for q in questions_db if q["topic"] == topic]
        if not self.quiz_questions:
            messagebox.showinfo("No Questions", "No questions available for this topic.")
            return

        random.shuffle(self.quiz_questions)  # Shuffle for variety
        self.q_index = 0
        self.score = 0
        self.output.delete("1.0", tk.END)  # Clear output for quiz result
        self.ask_next_question()

    def ask_next_question(self):
        if self.q_index < len(self.quiz_questions):
            q = self.quiz_questions[self.q_index]
            self.user_answer = simpledialog.askstring("Quiz", f"Q{self.q_index+1}: {q['question']}")
            correct = q['answer'].lower()

            if self.user_answer and self.user_answer.lower() in correct:
                self.output.insert(tk.END, f"Q{self.q_index+1}: {q['question']}\n")
                self.output.insert(tk.END, f"✅ Your Answer: {self.user_answer}\n\n")
                self.score += 1
            else:
                self.output.insert(tk.END, f"Q{self.q_index+1}: {q['question']}\n")
                self.output.insert(tk.END, f"❌ Your Answer: {self.user_answer}\n")
                self.output.insert(tk.END, f"✔ Correct Answer: {q['answer']}\n\n")

            self.q_index += 1
            self.ask_next_question()
        else:
            self.output.insert(tk.END, f"\n🎯 Final Score: {self.score}/{len(self.quiz_questions)}\n")
            messagebox.showinfo("Quiz Done", f"🎉 You scored {self.score}/{len(self.quiz_questions)}")

    def search_question(self):
        keyword = self.search_var.get().lower()
        self.output.delete("1.0", tk.END)
        results = [q for q in questions_db if keyword in q["question"].lower()]
        if results:
            for i, q in enumerate(results, 1):
                self.output.insert(tk.END, f"Q{i}: {q['question']}\n")
                self.output.insert(tk.END, f"A{i}: {q['answer']}\n\n")
        else:
            self.output.insert(tk.END, "❌ No questions found.\n")

    def clear_output(self):
        self.output.delete("1.0", tk.END)

# Launch the App
root = tk.Tk()
app = InterviewApp(root)
root.mainloop()
