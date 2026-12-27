# # Lab 08: Greedy Best-First Search
# ## Introduction
# ### What is a Greedy Algorithm?
# A greedy algorithm is a simple method that always chooses the best option available at the moment.
# It does not look at the future or think about the final result.
# It just picks what looks best right now.
# Because of this, it is very fast.
# However, sometimes the choice that looks best right now can lead us to a dead end or a bad result later.
#
# ### How Code 1 Works (Greedy Best-First Search)
# Code 1 is a pathfinding program on a grid map. The map has a Start (S), End (E), and Walls (#).
# The code works by guessing how far a cell is from the end using a math formula.
# The algorithm keeps a list of cells to check (the frontier). In every step, it looks at all the cells in the list and picks the one that has the smallest distance (h) to the goal. It does not care about how many steps it has already taken, nor does it care about walls blocking the path later. That is why it is "greedy".

# Task A: Greedy Coin Change (Where Greedy Works)
def greedy_coins(coins, amount):
    # 1. Sort the coins from biggest to smallest
    coins.sort(reverse=True)
    # List to save the taken coins
    result_coins = []
    # 2. Take the biggest coin that fits
    for coin in coins:
        # While loop as long as the coin is not bigger than the amount left
        while amount >= coin:
            result_coins.append(coin)
            amount = amount - coin  # Decrease the amount left
    # 3. Return the list of coins
    return result_coins
# 4. Test with the amounts 68, 41 and 99
test_amounts = [68, 41, 99]
available_coins = [25, 10, 5, 1]
for amt in test_amounts:
    # We create a copy of the coins list so the sorting doesn't affect future tests
    coins_used = greedy_coins(available_coins.copy(), amt)
    print(f"Amount : {amt}")
    print(f"Coins  : {coins_used}")
    print(f"Count  : {len(coins_used)}")
    print("-" * 20)

# ## Task B: Greedy Coin Change (Where Greedy Fails)
# **Table: Greedy vs Best Answer**
# | Coins System | Amount | Greedy Answer | Greedy Count | Best Answer (By Hand) | Best Count | Difference |
# | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
# | [4, 3, 1] | 6 | 4 + 1 + 1 | 3 coins | 3 + 3 | 2 coins | Greedy is 1 coin worse |
# | [9, 6, 5, 1] | 11 | 9 + 1 + 1 | 3 coins | 6 + 5 | 2 coins | Greedy is 1 coin worse |
#
# **Why did Greedy fail here, but not with 25, 10, 5, 1?**
# Greedy failed here because it only looks at the biggest coin available right now without thinking about the future. It took the '4' because it was the largest, leaving an amount of '2' which can only be made by two '1's. It didn't realize that taking '3 + 3' would be better. With standard coins (25, 10, 5, 1), taking the biggest coin first always naturally leaves an amount that can be perfectly solved with the remaining smaller coins. That is why greedy works perfectly for real money but fails for these custom coin systems.

# Task B: Testing the same function with different coins
print("Test 1: Coins [4, 3, 1], Amount 6")
coins_1 = greedy_coins([4, 3, 1], 6)
print(f"Coins : {coins_1}")
print(f"Count : {len(coins_1)}")
print("-" * 20)
print("Test 2: Coins [9, 6, 5, 1], Amount 11")
coins_2 = greedy_coins([9, 6, 5, 1], 11)
print(f"Coins : {coins_2}")
print(f"Count : {len(coins_2)}")

# ## Task C: Activity Selection
# **Results Analysis:**
# *   **Which rule gave the most events?** The **"Earliest End Time"** rule gave the most events (6 events).
# *   **Which rule gave the fewest?** The **"Shortest Duration"** (and Earliest Start) rule gave the fewest events (3 events).
# **Why is the "Earliest End Time" a good greedy rule?**
# The "Earliest End Time" rule is a good greedy strategy because it always leaves the maximum possible amount of free time for the remaining events. By choosing the event that finishes first, we don't block ourselves from attending other events that might start later. This guarantees that we can fit the maximum number of non-overlapping activities.

# Task C: Activity Selection
activities = [("A", 1, 4), ("B", 3, 5), ("C", 8, 6), ("D", 5, 7), ("E", 3, 9), ("F", 5, 9),
("G", 6, 10), ("H", 8, 11), ("I", 8, 12), ("J", 2, 14), ("K", 12, 16)]
def select_activities(activities, rule):
    # 1. Sort the events based on the chosen rule
    if rule == "earliest_end":
        # Sort by end time (index 2)
        sorted_acts = sorted(activities, key=lambda x: x[2])
    elif rule == "earliest_start":
        # Sort by start time (index 1)
        sorted_acts = sorted(activities, key=lambda x: x[1])
    elif rule == "shortest_duration":
        # Sort by duration (end - start)
        sorted_acts = sorted(activities, key=lambda x: x[2] - x[1])
    chosen = []
    last_end_time = 0  # Time when the last chosen event ends
    # 2. Go through them and choose
    for act in sorted_acts:
        name, start, end = act
        # If the event starts at or after the last end time, choose it
        if start >= last_end_time:
            chosen.append(act)
            last_end_time = end
    return chosen
# 3. Run with the three rules and print
rules = ["earliest_end", "earliest_start", "shortest_duration"]
for r in rules:
    selected = select_activities(activities, r)
    # Extract just the names for clean printing
    names = [act[0] for act in selected]
    print(f"Rule: {r}")
    print(f"Selected Events: {names}")
    print(f"Total Chosen: {len(selected)}")
    print("-" * 30)

# ## Task D: Greedy and A* on a Map
#
# In this task, we implement our own version of Greedy Best-First Search and A* algorithm.
# - **Greedy** uses only `h` (Manhattan distance to the goal) to choose the next cell.
# - **A*** uses `g + h` (cost from start + distance to goal) to choose the next cell, ensuring the shortest path.
# The map is printed using `o` for visited cells and `*` for the final path.

# Task D: Greedy and A* on a Map

# 1. The Map
grid = [
    "..........",
    "...#......",
    "...#......",
    "...#####..",
    ".S.#...#E.",
    "...#...#..",
    ".......##.",
    "..####.##.",
    ".......##.",
    "..........",
]

# 2. Helper Functions
def find(grid, letter):
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == letter:
                return (r, c)
    return None
def distance(cell, goal):
    # Manhattan distance (h)
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])
def neighbors(grid, cell):
    r, c = cell
    result = []
    # Up, Down, Left, Right
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != "#":
            result.append((nr, nc))
    return result
# 3. Greedy Search
def greedy(grid):
    start = find(grid, "S")
    goal = find(grid, "E")
    frontier = [start]
    came_from = {start: None}
    visited = []
    while len(frontier) > 0:
        # Find the cell with the smallest h (Greedy choice)
        best = frontier[0]
        for cell in frontier:
            if distance(cell, goal) < distance(best, goal):
                best = cell
        frontier.remove(best)
        visited.append(best)
        if best == goal:
            break

        for nxt in neighbors(grid, best):
            if nxt not in came_from:
                came_from[nxt] = best
                frontier.append(nxt)

    if goal not in came_from:
        return visited, []  # No path found

    # Rebuild path
    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]
    path.reverse()
    return visited, path

# 4. A* Search
def a_star(grid):
    start = find(grid, "S")
    goal = find(grid, "E")
    frontier = [start]
    came_from = {start: None}
    cost = {start: 0} # g value
    visited = []

    while len(frontier) > 0:
        # Find the cell with smallest g + h
        best = frontier[0]
        for cell in frontier:
            if cost[cell] + distance(cell, goal) < cost[best] + distance(best, goal):
                best = cell

        frontier.remove(best)
        visited.append(best)

        if best == goal:
            break

        for nxt in neighbors(grid, best):
            new_cost = cost[best] + 1
            # If new path to nxt is shorter, update it
            if nxt not in cost or new_cost < cost[nxt]:
                cost[nxt] = new_cost
                came_from[nxt] = best
                if nxt not in frontier:
                    frontier.append(nxt)

    if goal not in came_from:
        return visited, []  # No path found

    # Rebuild path
    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]
    path.reverse()
    return visited, path

# 5. Show Function
def show(grid, visited, path):
    for r in range(len(grid)):
        line = ""
        for c in range(len(grid[r])):
            ch = grid[r][c]
            if ch == "." or ch == "S" or ch == "E":
                if (r, c) in path:
                    ch = "*"
                elif (r, c) in visited:
                    ch = "o"
            line += ch
        print(line)

# 6. Run and Print Results
print("Greedy")
v_greedy, p_greedy = greedy(grid)
show(grid, v_greedy, p_greedy)
print(f"Visited cells : {len(v_greedy)}")
if len(p_greedy) > 0:
    print(f"Path length : {len(p_greedy) - 1}")
else:
    print("No path found")

print("\n" + "="*30 + "\n")

print("A*")
v_astar, p_astar = a_star(grid)
show(grid, v_astar, p_astar)
print(f"Visited cells : {len(v_astar)}")
if len(p_astar) > 0:
    print(f"Path length : {len(p_astar) - 1}")
else:
    print("No path found")

# ==========================================
# TEST 7: Open Map (No Walls)
# ==========================================
open_grid = [
    "..........",
    "..........",
    "..........",
    "..........",
    ".S......E.",
    "..........",
    "..........",
    "..........",
    "..........",
    "..........",
]

print("=== TEST 7: Open Map ===")

print("\n--- Greedy ---")
v_g, p_g = greedy(open_grid)
show(open_grid, v_g, p_g)  # Yeh aapka Task D wala simple show function hai
print(f"Visited cells : {len(v_g)}")
print(f"Path length   : {len(p_g)-1}")

print("\n--- A* ---")
v_a, p_a = a_star(open_grid)
show(open_grid, v_a, p_a)
print(f"Visited cells : {len(v_a)}")
print(f"Path length   : {len(p_a)-1}")

print("\n" + "="*40 + "\n")

# ==========================================
# TEST 9: Custom Map (With 3 Walls)
# ==========================================
custom_grid = [
    "..........",
    "...#......",
    "...#......",
    "...#......",
    ".S.#....E.",
    "...#......",
    "...#......",
    "...#......",
    "..........",
    "..........",
]

print("=== TEST 9: Custom Map ===")

print("\n--- Greedy ---")
v_g2, p_g2 = greedy(custom_grid)
show(custom_grid, v_g2, p_g2)
print(f"Visited cells : {len(v_g2)}")
print(f"Path length   : {len(p_g2)-1}")

print("\n--- A* ---")
v_a2, p_a2 = a_star(custom_grid)
show(custom_grid, v_a2, p_a2)
print(f"Visited cells : {len(v_a2)}")
print(f"Path length   : {len(p_a2)-1}")

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

# --- Helper Functions (Task D se) ---
def find(grid, letter):
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == letter:
                return (r, c)
    return None

def distance(cell, goal):
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

def neighbors(grid, cell):
    r, c = cell
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != "#":
            result.append((nr, nc))
    return result

def greedy(grid):
    start = find(grid, "S")
    goal = find(grid, "E")
    frontier = [start]
    came_from = {start: None}
    visited = []
    while len(frontier) > 0:
        best = frontier[0]
        for cell in frontier:
            if distance(cell, goal) < distance(best, goal):
                best = cell
        frontier.remove(best)
        visited.append(best)
        if best == goal: break
        for nxt in neighbors(grid, best):
            if nxt not in came_from:
                came_from[nxt] = best
                frontier.append(nxt)
    if goal not in came_from: return visited, []
    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]
    path.reverse()
    return visited, path

def a_star(grid):
    start = find(grid, "S")
    goal = find(grid, "E")
    frontier = [start]
    came_from = {start: None}
    cost = {start: 0}
    visited = []
    while len(frontier) > 0:
        best = frontier[0]
        for cell in frontier:
            if cost[cell] + distance(cell, goal) < cost[best] + distance(best, goal):
                best = cell
        frontier.remove(best)
        visited.append(best)
        if best == goal: break
        for nxt in neighbors(grid, best):
            new_cost = cost[best] + 1
            if nxt not in cost or new_cost < cost[nxt]:
                cost[nxt] = new_cost
                came_from[nxt] = best
                if nxt not in frontier:
                    frontier.append(nxt)
    if goal not in came_from: return visited, []
    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]
    path.reverse()
    return visited, path

# --- GUI Show Function ---
def show_gui(grid, visited, path, title):
    rows = len(grid)
    cols = len(grid[0])
    color_grid = np.zeros((rows, cols))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#':
                color_grid[r][c] = 1 # Wall
            elif grid[r][c] == 'S':
                color_grid[r][c] = 4 # Start
            elif grid[r][c] == 'E':
                color_grid[r][c] = 5 # End
            elif (r, c) in path:
                color_grid[r][c] = 3 # Path
            elif (r, c) in visited:
                color_grid[r][c] = 2 # Visited
            else:
                color_grid[r][c] = 0 # Free

    cmap = ListedColormap(['#FFFFFF', '#4D4D4D', '#85C1E9', '#F4D03F', '#58D68D', '#EC7063'])
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.imshow(color_grid, cmap=cmap, vmin=0, vmax=5)
    ax.set_xticks(np.arange(-0.5, cols, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, rows, 1), minor=True)
    ax.grid(which='minor', color='black', linestyle='-', linewidth=1)
    ax.tick_params(which='minor', bottom=False, left=False)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(title, fontsize=12, fontweight='bold')
    plt.show()

# ==========================================
# TEST 7: Open Map (No Walls)
# ==========================================
open_grid = [
    "..........",
    "..........",
    "..........",
    "..........",
    ".S......E.",
    "..........",
    "..........",
    "..........",
    "..........",
    "..........",
]

print("--- TEST 7: Open Map ---")
v_g, p_g = greedy(open_grid)
show_gui(open_grid, v_g, p_g, f"Test 7 (Open Map) - Greedy\nVisited: {len(v_g)}, Path: {len(p_g)-1}")

v_a, p_a = a_star(open_grid)
show_gui(open_grid, v_a, p_a, f"Test 7 (Open Map) - A*\nVisited: {len(v_a)}, Path: {len(p_a)-1}")

# ==========================================
# TEST 9: Custom Map (With 3 Walls)
# ==========================================
custom_grid = [
    "..........",
    "...#......",
    "...#......",
    "...#......",
    ".S.#....E.",
    "...#......",
    "...#......",
    "...#......",
    "..........",
    "..........",
]

print("--- TEST 9: Custom Map ---")
v_g2, p_g2 = greedy(custom_grid)
show_gui(custom_grid, v_g2, p_g2, f"Test 9 (Custom Map) - Greedy\nVisited: {len(v_g2)}, Path: {len(p_g2)-1}")

v_a2, p_a2 = a_star(custom_grid)
show_gui(custom_grid, v_a2, p_a2, f"Test 9 (Custom Map) - A*\nVisited: {len(v_a2)}, Path: {len(p_a2)-1}")
