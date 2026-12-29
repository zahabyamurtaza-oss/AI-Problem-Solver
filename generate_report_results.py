"""Saves tables (CSV) and graphs (PNG) for the report into results/."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from search.puzzle import ALGORITHMS, solve, state_at_depth
from search.search_algorithms import compare_algorithms
from testing.accuracy import run_accuracy


def save(frame, name, columns):
    frame.to_csv(f"results/{name}.csv", index=False)
    for i, column in enumerate(columns):
        ax = frame.plot.bar(x="Algorithm", y=column, legend=False, color="#3157C8", title=column)
        ax.figure.tight_layout(); ax.figure.savefig(f"results/{name}_{i + 1}.png", dpi=200); plt.close("all")


save(pd.DataFrame([{"Algorithm": n, "Path cost": r["path_cost"], "Nodes explored": r["nodes_explored"],
                    "Time (ms)": r["execution_time"]} for n, r in compare_algorithms().items()]),
     "grid_search", ["Path cost", "Nodes explored", "Time (ms)"])
for depth in (6, 12, 18):
    rows = []
    for name in ALGORITHMS:
        r = solve(state_at_depth(depth), name, limit=20)
        rows.append({"Algorithm": name, "Moves": r["moves"], "Nodes explored": r["nodes"],
                     "Time (ms)": r["time"], "Memory (KiB)": r["memory"]})
    save(pd.DataFrame(rows), f"puzzle_depth_{depth}", ["Nodes explored", "Time (ms)", "Memory (KiB)"])
for i, (title, rows) in enumerate(run_accuracy().items(), 1):
    pd.DataFrame(rows).to_csv(f"results/accuracy_{i}.csv", index=False)
    print(title, rows if i != 2 else "")
