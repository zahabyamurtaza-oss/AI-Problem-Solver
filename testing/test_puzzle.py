from search.puzzle import ALGORITHMS, GOAL, neighbors, solve, state_at_depth

start = state_at_depth(10)
for name in ALGORITHMS:
    result = solve(start, name, measure_memory=False)
    assert result["path"][0] == start and result["path"][-1] == GOAL, name
    assert all(b in neighbors(a) for a, b in zip(result["path"], result["path"][1:])), name
    if name not in ("DFS", "DLS", "Greedy"):
        assert result["moves"] == 10, name
    print(f"{name}: moves={result['moves']} nodes={result['nodes']} PASSED")
