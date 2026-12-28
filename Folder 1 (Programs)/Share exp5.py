from collections import deque

def solve():
    # State = (missionaries_left, cannibals_left, boat_side)
    start = (3, 3, 0)
    goal = (0, 0, 1)

    queue = deque([(start, [])])
    visited = set()

    def valid(m, c):
        if m < 0 or c < 0 or m > 3 or c > 3:
            return False

        # Left side
        if m > 0 and m < c:
            return False

        # Right side
        mr = 3 - m
        cr = 3 - c

        if mr > 0 and mr < cr:
            return False

        return True

    moves = [
        (1, 0), (2, 0),
        (0, 1), (0, 2),
        (1, 1)
    ]

    while queue:
        (m, c, boat), path = queue.popleft()

        if (m, c, boat) == goal:
            print("Solution:")
            for state in path + [(m, c, boat)]:
                print(state)
            return

        if (m, c, boat) in visited:
            continue

        visited.add((m, c, boat))

        for dm, dc in moves:
            if boat == 0:
                nm = m - dm
                nc = c - dc
                nb = 1
            else:
                nm = m + dm
                nc = c + dc
                nb = 0

            if valid(nm, nc):
                queue.append(((nm, nc, nb), path + [(m, c, boat)]))


solve()
