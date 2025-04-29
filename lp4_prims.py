#prims
import heapq

def prim_mst(graph, start):
    visited = set()
    min_heap = [(0, start)]  # (cost, node)
    total_cost = 0

    while min_heap:
        cost, node = heapq.heappop(min_heap)
        if node not in visited:
            visited.add(node)
            total_cost += cost
            for neighbor, weight in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(min_heap, (weight, neighbor))

    return total_cost

# Example graph as adjacency list
# Format: node: [(neighbor, weight), ...]
graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('A', 1), ('C', 1), ('D', 6)],
    'C': [('A', 3), ('B', 1), ('D', 2)],
    'D': [('B', 6), ('C', 2)]
}

cost = prim_mst(graph, 'A')
print("Total cost of MST:", cost)

