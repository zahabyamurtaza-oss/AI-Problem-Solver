from collections import deque
import heapq
import time


# Grid environment
GRID = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 0, 1, 0, 1],
    [0, 0, 1, 1, 1, 0, 1],
    [1, 1, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1],
    [1, 1, 1, 0, 1, 1, 1]
]

START = (0, 0)
GOAL = (6, 6)

# Some cells have higher movement costs
TERRAIN_COSTS = {
    (2, 2): 4,
    (3, 2): 3,
    (4, 2): 5,
    (5, 3): 3
}


def get_neighbors(position):
    row, col = position

    possible_moves = [
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1)
    ]

    neighbors = []

    for r, c in possible_moves:
        if 0 <= r < len(GRID) and 0 <= c < len(GRID[0]):
            if GRID[r][c] == 1:
                neighbors.append((r, c))

    return neighbors


def movement_cost(position):
    return TERRAIN_COSTS.get(position, 1)


def heuristic(position):
    return abs(position[0] - GOAL[0]) + abs(position[1] - GOAL[1])


def reconstruct_path(parent, goal):
    if goal not in parent:
        return []

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    return path


def prepare_result(path, visited, cost, start_time):
    return {
        "path": path,
        "visited": visited,
        "nodes_explored": len(visited),
        "path_cost": cost,
        "execution_time": (time.perf_counter() - start_time) * 1000,
        "success": len(path) > 0
    }


# 1. Breadth-First Search
def bfs():
    start_time = time.perf_counter()

    queue = deque([START])
    parent = {START: None}
    visited = []

    while queue:
        current = queue.popleft()
        visited.append(current)

        if current == GOAL:
            path = reconstruct_path(parent, GOAL)
            cost = sum(movement_cost(p) for p in path[1:])
            return prepare_result(path, visited, cost, start_time)

        for neighbor in get_neighbors(current):
            if neighbor not in parent:
                parent[neighbor] = current
                queue.append(neighbor)

    return prepare_result([], visited, 0, start_time)


# 2. Uniform Cost Search
def ucs():
    start_time = time.perf_counter()

    priority_queue = [(0, START)]
    parent = {START: None}
    costs = {START: 0}
    visited = []

    while priority_queue:
        current_cost, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.append(current)

        if current == GOAL:
            path = reconstruct_path(parent, GOAL)
            return prepare_result(
                path, visited, current_cost, start_time
            )

        for neighbor in get_neighbors(current):
            new_cost = current_cost + movement_cost(neighbor)

            if neighbor not in costs or new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parent[neighbor] = current
                heapq.heappush(
                    priority_queue, (new_cost, neighbor)
                )

    return prepare_result([], visited, 0, start_time)


# 3. Depth-First Search
def dfs():
    start_time = time.perf_counter()

    stack = [START]
    parent = {START: None}
    visited = []

    while stack:
        current = stack.pop()

        if current in visited:
            continue

        visited.append(current)

        if current == GOAL:
            path = reconstruct_path(parent, GOAL)
            cost = sum(movement_cost(p) for p in path[1:])
            return prepare_result(path, visited, cost, start_time)

        for neighbor in reversed(get_neighbors(current)):
            if neighbor not in parent:
                parent[neighbor] = current
                stack.append(neighbor)

    return prepare_result([], visited, 0, start_time)


# 4. Depth-Limited Search
def dls(limit=15):
    start_time = time.perf_counter()

    stack = [(START, 0)]
    parent = {START: None}
    best_depth = {START: 0}
    visited = []

    while stack:
        current, depth = stack.pop()

        if depth > best_depth[current]:
            continue

        visited.append(current)

        if current == GOAL:
            path = reconstruct_path(parent, GOAL)
            cost = sum(movement_cost(p) for p in path[1:])
            return prepare_result(path, visited, cost, start_time)

        if depth >= limit:
            continue

        for neighbor in reversed(get_neighbors(current)):
            new_depth = depth + 1

            if new_depth < best_depth.get(neighbor, float("inf")):
                best_depth[neighbor] = new_depth
                parent[neighbor] = current
                stack.append((neighbor, new_depth))

    return prepare_result([], visited, 0, start_time)


# 5. Iterative Deepening Search
def ids(max_depth=30):
    start_time = time.perf_counter()

    all_visited = []

    for limit in range(max_depth + 1):
        stack = [(START, 0, [START])]
        best_depth = {START: 0}

        while stack:
            current, depth, path = stack.pop()

            if depth > best_depth[current]:
                continue

            all_visited.append(current)

            if current == GOAL:
                cost = sum(movement_cost(p) for p in path[1:])
                return prepare_result(
                    path, all_visited, cost, start_time
                )

            if depth >= limit:
                continue

            for neighbor in reversed(get_neighbors(current)):
                if depth + 1 < best_depth.get(neighbor, float("inf")):
                    best_depth[neighbor] = depth + 1
                    stack.append(
                        (neighbor, depth + 1, path + [neighbor])
                    )

    return prepare_result([], all_visited, 0, start_time)


# 6. Greedy Best-First Search
def greedy_best_first():
    start_time = time.perf_counter()

    priority_queue = [(heuristic(START), START)]
    parent = {START: None}
    visited = []

    while priority_queue:
        _, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.append(current)

        if current == GOAL:
            path = reconstruct_path(parent, GOAL)
            cost = sum(movement_cost(p) for p in path[1:])
            return prepare_result(path, visited, cost, start_time)

        for neighbor in get_neighbors(current):
            if neighbor not in parent:
                parent[neighbor] = current
                heapq.heappush(
                    priority_queue,
                    (heuristic(neighbor), neighbor)
                )

    return prepare_result([], visited, 0, start_time)


# 7. A* Search
def astar():
    start_time = time.perf_counter()

    priority_queue = [(heuristic(START), 0, START)]
    parent = {START: None}
    costs = {START: 0}
    visited = []

    while priority_queue:
        _, current_cost, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.append(current)

        if current == GOAL:
            path = reconstruct_path(parent, GOAL)
            return prepare_result(
                path, visited, current_cost, start_time
            )

        for neighbor in get_neighbors(current):
            new_cost = current_cost + movement_cost(neighbor)

            if neighbor not in costs or new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parent[neighbor] = current

                priority = new_cost + heuristic(neighbor)

                heapq.heappush(
                    priority_queue,
                    (priority, new_cost, neighbor)
                )

    return prepare_result([], visited, 0, start_time)


# Run all algorithms for comparison
def compare_algorithms():
    algorithms = {
        "BFS": bfs,
        "UCS": ucs,
        "DFS": dfs,
        "DLS": dls,
        "IDS": ids,
        "Greedy Best-First": greedy_best_first,
        "A*": astar
    }

    results = {}

    for name, algorithm in algorithms.items():
        runs = [algorithm() for _ in range(30)]
        results[name] = runs[0]
        results[name]["execution_time"] = sum(r["execution_time"] for r in runs) / 30

    return results
