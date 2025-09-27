def turn_to_dir(current_dir, turn):
    if turn == "left":
        return (current_dir + 1) % 4
    elif turn == "right":
        return (current_dir + 3) % 4
    elif turn == "straight":
        return current_dir
    elif turn == "back":
        return (current_dir + 2) % 4

def move(x, y, dir_facing, dist):
    if dir_facing == 0:  # North
        return x, y + dist
    elif dir_facing == 1:  # East
        return x + dist, y
    elif dir_facing == 2:  # South
        return x, y - dist
    elif dir_facing == 3:  # West
        return x - dist, y

def simulate(N, instructions, sx, sy, tx, ty):
    turns = ["left", "right", "straight", "back"]
    for i in range(N):
        original_turn, dist = instructions[i]
        for alt_turn in turns:
            if alt_turn == original_turn:
                continue  # skip same
            # simulate journey
            x, y = sx, sy
            dir_facing = 0  # North
            for j in range(N):
                t, d = instructions[j]
                if j == i:
                    t = alt_turn
                dir_facing = turn_to_dir(dir_facing, t)
                x, y = move(x, y, dir_facing, d)
            if (x, y) == (tx, ty):
                print("Yes")
                print(f"{original_turn} {dist}")
                print(f"{alt_turn} {dist}")
                return
    print("No")

# Reading input
N = int(input())
instructions = []
for _ in range(N):
    t, d = input().split()
    instructions.append((t, int(d)))
sx, sy = map(int, input().split())
tx, ty = map(int, input().split())

simulate(N, instructions, sx, sy, tx, ty)
