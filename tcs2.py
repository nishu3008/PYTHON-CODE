import sys


# Calculate worth of a string
def string_worth(s):
    return sum(ord(c) - ord('a') + 1 for c in s)


def solve():
    # Read first line
    N, M = map(int, sys.stdin.readline().split())

    # Read strings
    strings = sys.stdin.readline().split()

    # Read costs
    costs = list(map(int, sys.stdin.readline().split()))

    # Worth of each string
    worths = [string_worth(s) for s in strings]

    # Store contradictions as adjacency
    contradicts = [[False] * N for _ in range(N)]
    for _ in range(M):
        a, b = sys.stdin.readline().split()
        i, j = strings.index(a), strings.index(b)
        contradicts[i][j] = True
        contradicts[j][i] = True

    # Budget
    budget = int(sys.stdin.readline())

    best = 0

    def backtrack(index, current_cost, current_worth, chosen):
        nonlocal best

        # Update best
        if current_worth > best:
            best = current_worth

        # If no more strings, stop
        if index >= N:
            return

        # Pruning: if adding all remaining worth won't beat best, skip
        remaining_max = sum(sorted(worths[index:], reverse=True))
        if current_worth + remaining_max <= best:
            return

        # Option 1: skip current string
        backtrack(index + 1, current_cost, current_worth, chosen)

        # Option 2: include current string (check cost + contradictions)
        if current_cost + costs[index] <= budget:
            conflict = False
            for c in chosen:
                if contradicts[index][c]:
                    conflict = True
                    break
            if not conflict:
                chosen.append(index)
                backtrack(index + 1, current_cost + costs[index], current_worth + worths[index], chosen)
                chosen.pop()

    backtrack(0, 0, 0, [])
    print(best)


if __name__ == "__main__":
    solve()
