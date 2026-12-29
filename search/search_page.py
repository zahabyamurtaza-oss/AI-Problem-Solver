import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from testing.performance_metrics import measure_peak_memory_kb
from ui_theme import page_header, section_header, style_axis
from search.search_algorithms import TERRAIN_COSTS, GRID, START, GOAL, bfs, ucs, dfs, dls, ids, greedy_best_first, astar, compare_algorithms


FUNCTIONS = {"BFS": bfs, "UCS": ucs, "DFS": dfs, "DLS": dls, "IDS": ids, "Greedy Best-First": greedy_best_first, "A*": astar}


def draw_search_grid(result):
    display = [[0 if cell == 1 else 1 for cell in row] for row in GRID]
    for r, c in result["visited"]: display[r][c] = 2
    for r, c in result["path"]: display[r][c] = 3
    display[START[0]][START[1]] = 4
    display[GOAL[0]][GOAL[1]] = 5
    cmap = ListedColormap(["#F8FAFC", "#26364D", "#F4C95D", "#25A47A", "#3157C8", "#D94F5C"])
    fig, ax = plt.subplots(figsize=(7, 5.8))
    ax.imshow(display, cmap=cmap, vmin=0, vmax=5)
    ax.set_xticks(range(len(GRID[0]))); ax.set_yticks(range(len(GRID)))
    ax.set_xticklabels(range(len(GRID[0]))); ax.set_yticklabels(range(len(GRID)))
    ax.set_xticks([x-.5 for x in range(1,len(GRID[0]))], minor=True)
    ax.set_yticks([y-.5 for y in range(1,len(GRID))], minor=True)
    ax.grid(which="minor", color="white", linewidth=1.5)
    ax.tick_params(which="minor", bottom=False, left=False, labelsize=10)
    ax.set_title("Explored states and solution path", fontsize=13, fontweight="bold", color="#17243A", pad=14)
    for (r, c), cost in TERRAIN_COSTS.items():
        ax.text(c, r, f"cost {cost}", ha="center", va="center", fontsize=8, color="#000000")
    ax.text(START[1], START[0], "S", ha="center", va="center", color="white", fontweight="bold", fontsize=12)
    ax.text(GOAL[1], GOAL[0], "G", ha="center", va="center", color="white", fontweight="bold", fontsize=12)
    for spine in ax.spines.values(): spine.set_visible(False)
    fig.tight_layout()
    return fig


def comparison_charts(frame):
    left, right = st.columns(2)
    with left:
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.bar(frame["Algorithm"], frame["Nodes Explored"], color="#3157C8", width=.65)
        style_axis(ax, "Nodes explored by algorithm", ylabel="Nodes")
        ax.tick_params(axis="x", rotation=35)
        fig.tight_layout(); st.pyplot(fig, width="stretch"); plt.close(fig)
    with right:
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.bar(frame["Algorithm"], frame["Execution Time (ms)"], color="#0F8B8D", width=.65)
        style_axis(ax, "Execution time comparison", ylabel="Milliseconds")
        ax.tick_params(axis="x", rotation=35)
        fig.tight_layout(); st.pyplot(fig, width="stretch"); plt.close(fig)


def show_search_page():
    page_header("Search Algorithms", "Explore uninformed and informed search strategies in a shared grid environment.")
    st.markdown("**Grid legend:** 🟦 Start · 🟥 Goal · 🟨 Explored cells · 🟩 Final path · ⬛ Obstacles")
    options = {
        "Breadth-First Search (BFS)": bfs, "Uniform Cost Search (UCS)": ucs,
        "Depth-First Search (DFS)": dfs, "Depth-Limited Search (DLS)": dls,
        "Iterative Deepening Search (IDS)": ids, "Greedy Best-First Search": greedy_best_first,
        "A* Search": astar
    }
    descriptions = {
        "Breadth-First Search (BFS)": "Explores nodes level by level; finds a shortest path when movement costs are equal.",
        "Uniform Cost Search (UCS)": "Expands the lowest-cost path first and considers terrain costs.",
        "Depth-First Search (DFS)": "Explores one branch deeply before backtracking.",
        "Depth-Limited Search (DLS)": "Uses depth-first search with a maximum depth limit.",
        "Iterative Deepening Search (IDS)": "Repeats depth-limited search with increasing depth limits.",
        "Greedy Best-First Search": "Selects the next node using its estimated distance to the goal.",
        "A* Search": "Combines the cost already travelled with estimated remaining cost."
    }
    section_header("Run a search strategy", "Choose an algorithm, then inspect its path and measured performance.")
    selected = st.selectbox("Search algorithm", list(options.keys()))
    st.info(descriptions[selected])
    limit = st.slider("Depth limit", 1, 30, 15) if selected == "Depth-Limited Search (DLS)" else 15
    if st.button("Run selected algorithm", type="primary", key="run_search_algorithm"):
        result = dls(limit) if selected == "Depth-Limited Search (DLS)" else options[selected]()
        st.session_state.search_result = result
        st.session_state.search_name = selected
    if "search_result" in st.session_state:
        result = st.session_state.search_result
        section_header("Algorithm result", st.session_state.search_name)
        if result["success"]: st.success("Goal reached successfully.")
        else: st.warning("No path was found with the selected settings.")
        c1,c2,c3 = st.columns(3)
        c1.metric("Nodes explored", result["nodes_explored"])
        c2.metric("Path cost", result["path_cost"])
        c3.metric("Execution time", f"{result['execution_time']:.4f} ms")
        left,right = st.columns([.85,1.15])
        with left:
            st.write("**Path coordinates**")
            st.code(str(result["path"] if result["path"] else "No path found."))
        with right:
            fig = draw_search_grid(result); st.pyplot(fig, width="stretch"); plt.close(fig)
    st.divider()
    section_header("Compare all seven algorithms", "All algorithms are evaluated in the same grid environment.")
    if st.button("Run algorithm comparison", type="primary", key="compare_search_algorithms"):
        results = compare_algorithms()
        rows = [{"Peak memory (KiB)": measure_peak_memory_kb(FUNCTIONS[name]),"Algorithm":name,"Success":"Yes" if r["success"] else "No","Nodes Explored":r["nodes_explored"],"Path Cost":r["path_cost"],"Execution Time (ms)":round(r["execution_time"],4)} for name,r in results.items()]
        st.session_state.search_comparison = pd.DataFrame(rows)
        st.session_state.search_all_results = results
    if "search_comparison" in st.session_state:
        frame = st.session_state.search_comparison
        st.dataframe(frame, width="stretch", hide_index=True, row_height=44)
        comparison_charts(frame)
        chosen = st.selectbox("View an algorithm's explored path", list(st.session_state.search_all_results.keys()), key="search_comparison_path")
        fig = draw_search_grid(st.session_state.search_all_results[chosen]); st.pyplot(fig, width="stretch"); plt.close(fig)
