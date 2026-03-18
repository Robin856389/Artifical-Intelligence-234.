import heapq
import random

# Grid size
N = 20   # you can change to 70

# Generate grid with obstacle density
def generate_grid(n, density):
    grid = []
    for i in range(n):
        row = []
        for j in range(n):
            if random.random() < density:
                row.append(1)  # obstacle
            else:
                row.append(0)  # free
        grid.append(row)
    return grid


# Heuristic: Manhattan Distance
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# A* Algorithm
def astar(grid, start, goal):
    n = len(grid)
    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}
    g_cost = {start: 0}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path

        # 4-directional movement
        neighbors = [
            (current[0]+1, current[1]),
            (current[0]-1, current[1]),
            (current[0], current[1]+1),
            (current[0], current[1]-1)
        ]

        for neighbor in neighbors:
            x, y = neighbor

            if 0 <= x < n and 0 <= y < n and grid[x][y] == 0:
                new_cost = g_cost[current] + 1

                if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                    g_cost[neighbor] = new_cost
                    f_cost = new_cost + heuristic(neighbor, goal)
                    heapq.heappush(open_list, (f_cost, neighbor))
                    came_from[neighbor] = current

    return None


# Print grid with path
def print_grid(grid, path):
    grid_copy = [row[:] for row in grid]

    if path:
        for (x, y) in path:
            grid_copy[x][y] = '*'

    for row in grid_copy:
        print(" ".join(str(cell) for cell in row))


# ---------------- MAIN ---------------- #

# Density levels: low=0.2, medium=0.3, high=0.4
density = 0.3

grid = generate_grid(N, density)

start = (0, 0)
goal = (N-1, N-1)

# Ensure start & goal are free
grid[start[0]][start[1]] = 0
grid[goal[0]][goal[1]] = 0

path = astar(grid, start, goal)

# Output
if path:
    print("Path found!")
    print("Path length:", len(path))
else:
    print("No path found!")

print("\nGrid (0=free, 1=obstacle, *=path):")
print_grid(grid, path)