from collections import deque

def water_jug():
    capacity1 = 4
    capacity2 = 3
    target = 2

    queue = deque([(0, 0)])
    visited = set()

    while queue:
        a, b = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        print(a, b)

        if a == target or b == target:
            print("Target reached!")
            return

        states = [
            (capacity1, b),              # Fill jug 1
            (a, capacity2),              # Fill jug 2
            (0, b),                      # Empty jug 1
            (a, 0),                      # Empty jug 2
            (a - min(a, capacity2-b),
             b + min(a, capacity2-b)),  # Pour 1 -> 2
            (a + min(b, capacity1-a),
             b - min(b, capacity1-a))   # Pour 2 -> 1
        ]

        for state in states:
            if state not in visited:
                queue.append(state)


water_jug()
