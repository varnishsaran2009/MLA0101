
from collections import deque

def bfs(graph, start, goal):

    visited = set()
    queue = deque([[start]])

    while queue:

        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbour in graph[node]:
                new_path = path + [neighbour]
                queue.append(new_path)

    return None


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

start = input("Enter starting location: ").upper()
goal = input("Enter destination: ").upper()

path = bfs(graph, start, goal)

if path:
    print("Shortest Path:", " -> ".join(path))
    print("Distance:", len(path) - 1)
else:
    print("Path not found")
