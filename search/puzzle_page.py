import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from search.puzzle import ALGORITHMS, manhattan, misplaced, solve, state_at_depth
from ui_theme import page_header, section_header, style_axis
from visual import draw_tree

LEVELS = {"Easy (6 moves)": 6, "Medium (12 moves)": 12, "Hard (18 moves)": 18}


def grid_text(state):
    return "\n".join(" ".join(str(t) if t else "_" for t in state[i:i + 3]) for i in (0, 3, 6))


def show_board(state):
    cells = "".join(
        f'<div style="background:{"#3157C8" if t else "#DCE4EF"};color:#fff;font-size:1.7rem;font-weight:700;'
        f'text-align:center;padding:14px 0;border-radius:8px">{t or ""}</div>' for t in state)
    st.markdown(f'<div style="display:grid;grid-template-columns:repeat(3,64px);gap:6px">{cells}</div>',
                unsafe_allow_html=True)


def show_puzzle_page():
    page_header("8-Puzzle", "Slide tiles until the board reads 1 to 8. Compare all seven search strategies.")
    a, b, c = st.columns(3)
    level = a.selectbox("Start state", list(LEVELS))
    name = b.selectbox("Algorithm", ALGORITHMS, index=6)
    h_name = c.selectbox("Heuristic (Greedy and A*)", ["Manhattan distance", "Misplaced tiles"])
    heuristic = manhattan if h_name == "Manhattan distance" else misplaced
    limit = st.slider("Depth limit (DLS only)", 1, 30, 20)
    start = state_at_depth(LEVELS[level])
    show_board(start)

    if st.button("Solve puzzle", type="primary"):
        st.session_state.puzzle = (start, name, solve(start, name, heuristic, limit))
    if "puzzle" in st.session_state and st.session_state.puzzle[:2] == (start, name):
        result = st.session_state.puzzle[2]
        if not result["path"]:
            st.warning("No solution within this depth limit. Raise the limit and solve again.")
        x, y, z, w = st.columns(4)
        x.metric("Solution moves", result["moves"] if result["path"] else "none")
        y.metric("Nodes explored", result["nodes"])
        z.metric("Time", f"{result['time']:.2f} ms")
        w.metric("Peak memory", f"{result['memory']} KiB")
        path = result["path"]
        if path:
            section_header("Solution path")
            step = st.slider("Step", 0, len(path) - 1, 0) if len(path) > 1 else 0
            show_board(path[step])

        section_header("Search tree", "Up to 15 states, in the order the algorithm expands them. Green states are on the solution path.")
        children = {}
        for state, parent in result["parent"].items():
            children.setdefault(parent, []).append(state)
        shown, parents = [start], [None]
        for s in result["order"]:
            if s in shown:
                for child in children.get(s, []):
                    if len(shown) < 15:
                        parents.append(shown.index(s))
                        shown.append(child)
        fig = draw_tree(parents, [grid_text(s) for s in shown],
                        ["#C9F0DF" if s in path else "#FFFFFF" for s in shown], f"{name} search tree")
        st.pyplot(fig, width="stretch"); plt.close(fig)

    st.divider()
    section_header("Compare all seven", "Same start state for every algorithm.")
    if st.button("Compare on this puzzle", type="primary"):
        rows = []
        with st.spinner("Running all algorithms..."):
            for algorithm in ALGORITHMS:
                r = solve(start, algorithm, heuristic, limit)
                rows.append({"Algorithm": algorithm, "Solved": "Yes" if r["path"] else "No",
                             "Moves": r["moves"], "Nodes explored": r["nodes"],
                             "Time (ms)": round(r["time"], 2), "Peak memory (KiB)": r["memory"]})
        st.session_state.puzzle_table = (level, h_name, pd.DataFrame(rows))
    if "puzzle_table" in st.session_state:
        used_level, used_h, table = st.session_state.puzzle_table
        st.caption(f"Results for {used_level}, {used_h}.")
        st.dataframe(table, width="stretch", hide_index=True)
        for column, col in zip(["Nodes explored", "Time (ms)", "Peak memory (KiB)"], st.columns(3)):
            fig, ax = plt.subplots(figsize=(5, 4))
            ax.bar(table["Algorithm"], table[column], color="#3157C8")
            style_axis(ax, column + " (log scale)")
            ax.set_yscale("log"); ax.tick_params(axis="x", rotation=45)
            fig.tight_layout(); col.pyplot(fig, width="stretch"); plt.close(fig)
