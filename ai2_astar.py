import heapq

class Node: 
    def __init__(self, position, parent=None, g=0, h=0): 
        self.position = position  # (x, y) 
        self.parent = parent 
        self.g = g  # Cost from start to current node 
        self.h = h  # Heuristic cost from current node to goal 
        self.f = g + h  # Total estimated cost

    def __lt__(self, other):
        return self.f < other.f

def heuristic(a, b): 
    return abs(a[0] - b[0]) + abs(a[1] - b[1])  # Manhattan distance

def astar(grid, start, goal): 
    open_list = [] 
    closed_set = set() 
    start_node = Node(start, None, 0, heuristic(start, goal)) 
    heapq.heappush(open_list, start_node)

    while open_list:
        current_node = heapq.heappop(open_list)
    
        if current_node.position == goal:
            path = []
            while current_node:
                path.append(current_node.position)
                current_node = current_node.parent
            return path[::-1]
    
        closed_set.add(current_node.position)
    
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:  # Up, Down, Left, Right
            neighbor_pos = (current_node.position[0] + dx, current_node.position[1] + dy)
            if (0 <= neighbor_pos[0] < len(grid) and 0 <= neighbor_pos[1] < len(grid[0]) 
                and grid[neighbor_pos[0]][neighbor_pos[1]] == 0 and neighbor_pos not in closed_set):
                g_cost = current_node.g + 1
                h_cost = heuristic(neighbor_pos, goal)
                neighbor_node = Node(neighbor_pos, current_node, g_cost, h_cost)
                heapq.heappush(open_list, neighbor_node)

    return None  # No path found

# Example grid where 0 = empty space, 1 = obstacle
grid = [
    [0, 1, 0, 0, 0], 
    [0, 1, 0, 1, 0], 
    [0, 0, 0, 1, 0], 
    [0, 1, 1, 1, 0], 
    [0, 0, 0, 0, 0]
] 

start = (0, 0)  # Start position
goal = (4, 4)   # Goal position

path = astar(grid, start, goal) 
print("Path:", path)

