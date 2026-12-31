
import heapq

# Hospital map
hospital = {
    'Pharmacy': {'A': 2, 'B': 4},
    'A': {'Pharmacy': 2, 'C': 2},
    'B': {'Pharmacy': 4, 'C': 1, 'D': 3},
    'C': {'A': 2, 'B': 1, 'ICU': 3},
    'D': {'B': 3, 'ICU': 2},
    'ICU': {'C': 3, 'D': 2}
}

# Estimated distance to ICU
heuristic = {
    'Pharmacy': 5,
    'A': 4,
    'B': 3,
    'C': 2,
    'D': 1,
    'ICU': 0
}

def astar(start, goal, blocked=None):
    if blocked is None:
        blocked = []

    priority_queue = [(heuristic[start], 0, start, [start])]
    visited = set()

    while priority_queue:
        f, cost, current, path = heapq.heappop(priority_queue)

        if current == goal:
            return path, cost

        if current in visited:
            continue

        visited.add(current)

        for neighbour, distance in hospital[current].items():

            if neighbour in blocked:
                continue

            if neighbour not in visited:
                new_cost = cost + distance
                new_f = new_cost + heuristic[neighbour]

                heapq.heappush(
                    priority_queue,
                    (new_f, new_cost, neighbour,
                     path + [neighbour])
                )

    return None, float('inf')


# Main program
print("HOSPITAL DELIVERY ROBOT")
print("-----------------------")

start = 'Pharmacy'
goal = 'ICU'

# Normal delivery
print("\n1. Normal Delivery")
path, cost = astar(start, goal)

if path:
    print("Route:", " -> ".join(path))
    print("Total Cost:", cost)

# Unexpected obstacle
print("\n2. Blocked Corridor")
blocked = ['C']

path, cost = astar(start, goal, blocked)

if path:
    print("Alternative Route:", " -> ".join(path))
    print("Total Cost:", cost)
else:
    print("No safe route available")

# Urgent delivery
print("\n3. Urgent Delivery")
path, cost = astar(start, goal)

if path:
    print("Priority: HIGH")
    print("Selected Route:", " -> ".join(path))
    print("Total Cost:", cost)
    print("Emergency medicine delivered successfully")
