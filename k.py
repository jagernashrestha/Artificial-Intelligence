import heapq

class Node:
    def __init__(self, state, parent=None, g=0, h=0):
        self.state = state  # Current node/state
        self.parent = parent  # Parent node
        self.g = g  # Cost from start node to this node
        self.h = h  # Heuristic cost from this node to goal
        self.f = g + h  # Total estimated cost

    def __lt__(self, other):
        return self.f < other.f  # Compare nodes based on f-cost

def a_star_search(start, goal, neighbors, heuristic):
    open_list = []  # Min-heap (priority queue)
    heapq.heappush(open_list, Node(start, g=0, h=heuristic(start, goal)))
    
    closed_set = set()  # Stores visited nodes
    g_costs = {start: 0}  # Stores best known cost to reach each node

    while open_list:
        current = heapq.heappop(open_list)  # Get node with lowest f-cost

        if current.state == goal:
            path = []
            while current:
                path.append(current.state)
                current = current.parent
            return path[::-1]  # Return reversed path
        
        closed_set.add(current.state)

        for neighbor, cost in neighbors(current.state):  # Get neighbors
            if neighbor in closed_set:
                continue

            tentative_g = current.g + cost

            if neighbor not in g_costs or tentative_g < g_costs[neighbor]:
                g_costs[neighbor] = tentative_g
                heapq.heappush(open_list, Node(neighbor, current, tentative_g, heuristic(neighbor, goal)))

    return None  # No path found

# Example usage
def heuristic(node, goal):
    # Example heuristic: Manhattan distance (for grids)
    return abs(node[0] - goal[0]) + abs(node[1] - goal[1])

def neighbors(node):
    x, y = node
    possible_moves = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
    return [(move, 1) for move in possible_moves]  # Assuming cost = 1

start = (0, 0)
goal = (5, 5)
path = a_star_search(start, goal, neighbors, heuristic)

print("Shortest Path:", path)
