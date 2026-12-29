"""8-puzzle solved with all seven search strategies. State = tuple of 9, 0 is blank."""
import heapq, itertools, time, tracemalloc
from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
ALGORITHMS = ["BFS", "UCS", "DFS", "DLS", "IDS", "Greedy", "A*"]


def neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new = list(state)
            new[blank], new[r * 3 + c] = new[r * 3 + c], 0
            yield tuple(new)


def manhattan(state):
    return sum(abs(i // 3 - (t - 1) // 3) + abs(i % 3 - (t - 1) % 3)
               for i, t in enumerate(state) if t)


def misplaced(state):
    return sum(1 for i, t in enumerate(state) if t and t != GOAL[i])


def state_at_depth(depth):
    """A start state whose shortest solution has exactly `depth` moves."""
    level, seen = [GOAL], {GOAL}
    for _ in range(depth):
        level = [n for s in level for n in neighbors(s) if not (n in seen or seen.add(n))]
    return level[len(level) // 2]


def _run(start, name, heuristic, limit):
    priority = {"UCS": lambda g, s: g, "Greedy": lambda g, s: heuristic(s),
                "A*": lambda g, s: g + heuristic(s)}.get(name)
    order_id = itertools.count()
    frontier = deque([(0, 0, 0, start)])
    if priority:
        frontier = [(priority(0, start), 0, 0, start)]
    best, parent, order = {start: 0}, {start: None}, []
    while frontier:
        if priority:
            item = heapq.heappop(frontier)
        else:
            item = frontier.popleft() if name == "BFS" else frontier.pop()
        g, state = item[2], item[3]
        if g > best[state]:
            continue
        order.append(state)
        if state == GOAL:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1], order, parent
        if g >= limit:
            continue
        for nxt in neighbors(state):
            # Plain DFS never revisits; the others reopen a state only via a shorter route.
            if (nxt not in best) if name == "DFS" else (g + 1 < best.get(nxt, 10**9)):
                best[nxt], parent[nxt] = g + 1, state
                value = priority(g + 1, nxt) if priority else 0
                entry = (value, next(order_id), g + 1, nxt)
                if priority:
                    heapq.heappush(frontier, entry)
                else:
                    frontier.append(entry)
    return [], order, parent


def solve(start, name, heuristic=manhattan, limit=20, measure_memory=True):
    def execute():
        if name == "IDS":
            total = 0
            for depth in range(32):
                path, order, parent = _run(start, "DLS", heuristic, depth)
                total += len(order)
                if path:
                    break
            return path, order, parent, total
        path, order, parent = _run(start, name, heuristic, limit if name == "DLS" else 10**9)
        return path, order, parent, len(order)

    begin = time.perf_counter()
    path, order, parent, explored = execute()
    elapsed = (time.perf_counter() - begin) * 1000
    peak = None
    if measure_memory:
        tracemalloc.start()
        execute()
        peak = round(tracemalloc.get_traced_memory()[1] / 1024, 1)
        tracemalloc.stop()
    return {"path": path, "order": order, "parent": parent, "nodes": explored,
            "moves": len(path) - 1 if path else None, "time": elapsed, "memory": peak}
