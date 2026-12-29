import gc
import json
import tracemalloc
from pathlib import Path

from search.search_algorithms import (
    bfs, ucs, dfs, dls, ids, greedy_best_first, astar
)
from game.game_algorithms import find_best_move
from optimization.optimization_algorithms import hill_climbing, genetic_algorithm
from fuzzy_logic.fuzzy_algorithms import calculate_priority


def measure_peak_memory_kb(function):
    """
    Measure peak traced Python memory allocated while a function runs.
    This is not total operating-system or whole-process RAM usage.
    """
    gc.collect()
    tracemalloc.start()

    try:
        function()
        current_bytes, peak_bytes = tracemalloc.get_traced_memory()
        return round(peak_bytes / 1024, 3)
    finally:
        tracemalloc.stop()


def run_memory_benchmarks():
    """Measure peak traced memory for representative algorithm runs."""
    empty_board = [""] * 9

    benchmarks = [
        ("Search", "Breadth-First Search (BFS)", bfs),
        ("Search", "Uniform Cost Search (UCS)", ucs),
        ("Search", "Depth-First Search (DFS)", dfs),
        ("Search", "Depth-Limited Search (DLS)", lambda: dls(15)),
        ("Search", "Iterative Deepening Search (IDS)", ids),
        ("Search", "Greedy Best-First Search", greedy_best_first),
        ("Search", "A* Search", astar),
        (
            "Game Playing",
            "Minimax",
            lambda: find_best_move(empty_board.copy(), "Minimax")
        ),
        (
            "Game Playing",
            "Alpha-Beta Pruning",
            lambda: find_best_move(empty_board.copy(), "Alpha-Beta Pruning")
        ),
        (
            "Optimization",
            "Hill Climbing",
            lambda: hill_climbing(max_restarts=30)
        ),
        (
            "Optimization",
            "Genetic Algorithm",
            lambda: genetic_algorithm(
                population_size=100,
                generations=200,
                mutation_rate=0.10,
                seed=42
            )
        ),
        (
            "Fuzzy Logic",
            "Fuzzy Priority Inference",
            lambda: calculate_priority(7, 8)
        )
    ]

    results = []

    for category, name, function in benchmarks:
        peak_kb = measure_peak_memory_kb(function)
        results.append({
            "AI module": category,
            "Algorithm": name,
            "Peak traced memory (KiB)": peak_kb
        })

    results_folder = Path(__file__).resolve().parents[1] / "results"
    results_folder.mkdir(exist_ok=True)

    report_path = results_folder / "memory_evaluation.json"
    with open(report_path, "w", encoding="utf-8") as report_file:
        json.dump(
            {
                "measurement": "Peak traced Python memory in KiB",
                "note": (
                    "This measures peak Python allocations traced during each "
                    "function call, not total operating-system or process RAM."
                ),
                "results": results
            },
            report_file,
            indent=4
        )

    return results
