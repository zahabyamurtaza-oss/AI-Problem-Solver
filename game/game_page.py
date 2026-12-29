import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from game.game_tree import draw_game_tree
from ui_theme import page_header, section_header, style_axis
from game.game_algorithms import check_winner, find_best_move, compare_game_algorithms


def start_new_game():
    st.session_state.game_board = [""] * 9
    st.session_state.game_last_result = None
    st.session_state.game_comparison = None


def show_game_page():
    if "game_board" not in st.session_state: start_new_game()
    page_header("Game Playing", "Play Tic-Tac-Toe against an AI opponent and compare its decision-making algorithms.")
    algorithm = st.selectbox("AI decision algorithm", ["Minimax", "Alpha-Beta Pruning"])
    c1,c2,c3 = st.columns(3)
    c1.metric("Human player", "X"); c2.metric("AI player", "O"); c3.metric("Board size", "3 × 3")
    st.caption("Choose an empty square to make your move. The AI responds automatically.")
    board = st.session_state.game_board
    outcome = check_winner(board)
    section_header("Tic-Tac-Toe board", "You play X. The computer plays O.")
    for row in range(3):
        cols = st.columns(3, gap="medium")
        for col in range(3):
            idx = row*3+col
            value = board[idx]
            label = "✕" if value == "X" else ("●" if value == "O" else "Choose")
            if cols[col].button(label, key=f"game_cell_{idx}", width="stretch", disabled=(value != "" or outcome is not None)):
                board[idx] = "X"
                if check_winner(board) is None:
                    ai = find_best_move(board, algorithm)
                    move = ai["move"]
                    if move is not None: board[move] = "O"
                    st.session_state.game_last_result = {"algorithm":algorithm,"nodes_explored":ai["nodes_explored"],"execution_time":ai["execution_time"],"score":ai["score"],"move":move}
                st.session_state.game_board = board
                st.rerun()
    outcome = check_winner(st.session_state.game_board)
    if outcome == "X": st.success("Congratulations! You won.")
    elif outcome == "O": st.error("The AI won this game.")
    elif outcome == "Draw": st.warning("The game ended in a draw.")
    else: st.info("Game in progress — select an empty square.")
    if st.session_state.game_last_result:
        last = st.session_state.game_last_result
        section_header("AI decision details", f"Algorithm used: {last['algorithm']}")
        a,b,c = st.columns(3)
        a.metric("Nodes explored", last["nodes_explored"])
        b.metric("Decision time", f"{last['execution_time']:.4f} ms")
        c.metric("AI selected cell", str(last["move"]))
        st.caption(f"Minimax evaluation score: {last['score']}")
    st.divider()
    section_header("Algorithm comparison", "Compare both algorithms on the current board without changing the game.")
    if st.button("Compare Minimax and Alpha-Beta", type="primary", disabled=(outcome is not None)):
        data = compare_game_algorithms(st.session_state.game_board.copy())
        rows = [{"Algorithm":n,"Selected move":d["move"],"Evaluation score":d["score"],"Nodes explored":d["nodes_explored"],"Execution time (ms)":round(d["execution_time"],4)} for n,d in data.items()]
        st.session_state.game_comparison = pd.DataFrame(rows)
    if st.session_state.game_comparison is not None:
        frame = st.session_state.game_comparison
        st.dataframe(frame, width="stretch", hide_index=True, row_height=44)
        fig,ax = plt.subplots(figsize=(8,4))
        ax.bar(frame["Algorithm"], frame["Nodes explored"], color=["#3157C8","#0F8B8D"], width=.5)
        style_axis(ax,"Search nodes examined by each game algorithm",ylabel="Nodes explored")
        fig.tight_layout(); st.pyplot(fig,width="stretch"); plt.close(fig)
        st.caption("Alpha-Beta Pruning reduces unnecessary search while preserving the optimal Minimax decision.")
    st.divider()
    section_header("Game tree", "Next three moves with Minimax values. Grey nodes are skipped by Alpha-Beta.")
    current = st.session_state.game_board
    usable = current.count("") <= 4 and check_winner(current) is None and current.count("X") > current.count("O")
    sample = current if usable else ["X","O","X","","O","","","X",""]
    st.caption("Showing your current board." if usable else "Showing a sample position (your board appears here once 4 or fewer squares are empty).")
    fig = draw_game_tree(sample); st.pyplot(fig, width="stretch"); plt.close(fig)
    left,right = st.columns([1,3])
    with left:
        if st.button("Restart game", type="primary", width="stretch"):
            start_new_game(); st.rerun()
