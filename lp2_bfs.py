from collections import deque

def bfs_recursive(graph, queue, visited):
    if not queue:
        return
    node = queue.popleft()
    print(node, end=" ")
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited and neighbor not in queue:
            queue.append(neighbor)
    bfs_recursive(graph, queue, visited)

# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

# Start BFS
start = 'A'

bfs_recursive(graph, deque([start]), set())

