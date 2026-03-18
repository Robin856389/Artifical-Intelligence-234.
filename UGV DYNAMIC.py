import heapq
import random
import time

N = 20  # Grid size

# Generate initial empty grid
def create_grid(n):
    return [[0 for _ in range(n)] for _ in range(n)]


# Add dynamic obstacles randomly
def update_dynamic_obstacles(grid, density=0.2):
    n = len(grid)
    for i in range(n):
        for j in range(n):
            if random.random() < density:
                grid[i][j] = 1
            else:
                grid[i][j] = 0
    return grid


# Heuristic (Manhattan distance)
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


# Simulate UGV navigation with dynamic obstacles
def ugv_navigation(start, goal):
    grid = create_grid(N)
    current = start
    path_taken = [current]

    steps = 0

    while current != goal:
        steps += 1

        # Update obstacles dynamically
        grid = update_dynamic_obstacles(grid, density=0.2)

        # Ensure current and goal are not blocked
        grid[current[0]][current[1]] = 0
        grid[goal[0]][goal[1]] = 0

        # Replan path
        path = astar(grid, current, goal)

        if path is None:
            print("No path available! Replanning failed.")
            return path_taken

        # Move one step along path
        next_step = path[1]
        current = next_step
        path_taken.append(current)

        print(f"Step {steps}: Moved to {current}")

        # Optional delay for visualization
        time.sleep(0.1)

    print("Goal reached!")
    return path_taken


# ---------------- MAIN ---------------- #

start = (0, 0)
goal = (N-1, N-1)

path = ugv_navigation(start, goal)

print("\nFinal Path Taken:")
print(path)
print("Total Steps:", len(path))