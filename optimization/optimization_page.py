import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from ui_theme import page_header, section_header, style_axis
from optimization.optimization_algorithms import BOARD_SIZE, hill_climbing, genetic_algorithm


def draw_chessboard(solution):
    fig,ax = plt.subplots(figsize=(6.4,6.4))
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            color = "#F1F5FB" if (row+col)%2==0 else "#7890B0"
            ax.add_patch(plt.Rectangle((col,BOARD_SIZE-1-row),1,1,facecolor=color,edgecolor="white",linewidth=1))
    for col,row in enumerate(solution):
        ax.text(col+.5,BOARD_SIZE-1-row+.5,"♛",ha="center",va="center",fontsize=26,color="#172B4D")
    ax.set_xlim(0,8); ax.set_ylim(0,8); ax.set_xticks(range(8)); ax.set_yticks(range(8))
    ax.set_xticklabels(list("ABCDEFGH"),fontsize=10); ax.set_yticklabels(range(8,0,-1),fontsize=10)
    ax.set_aspect("equal"); ax.set_title("8-Queens solution",fontsize=14,fontweight="bold",color="#17243A",pad=14)
    for spine in ax.spines.values(): spine.set_visible(False)
    fig.tight_layout(); return fig


def show_optimization_page():
    page_header("Optimization Algorithms", "Solve the 8-Queens problem using local search and evolutionary optimization.")
    st.info("**Objective:** Place eight queens on the chessboard so that no two queens attack each other.")
    algorithm = st.selectbox("Optimization method",["Hill Climbing","Genetic Algorithm"])
    section_header("Algorithm settings")
    if algorithm == "Hill Climbing":
        restarts = st.slider("Maximum random restarts",5,100,30,5)
        if st.button("Run Hill Climbing",type="primary"):
            st.session_state.optimization_result = hill_climbing(restarts)
            st.session_state.optimization_name = algorithm
    else:
        l,r = st.columns(2)
        with l:
            population = st.slider("Population size",20,200,100,20)
            generations = st.slider("Number of generations",50,500,200,50)
        with r:
            mutation = st.slider("Mutation rate",.01,.50,.10,.01)
            seed = st.number_input("Random seed",0,10000,42)
        if st.button("Run Genetic Algorithm",type="primary"):
            st.session_state.optimization_result = genetic_algorithm(population,generations,mutation,int(seed))
            st.session_state.optimization_name = algorithm
    if "optimization_result" in st.session_state:
        result = st.session_state.optimization_result
        section_header("Solution results",st.session_state.optimization_name)
        if result["success"]: st.success("A valid 8-Queens solution was found.")
        else: st.warning("A complete solution was not found in this run. The best candidate is displayed.")
        a,b,c = st.columns(3)
        a.metric("Conflicts",result["conflicts"]); b.metric("Execution time",f"{result['execution_time']:.4f} ms"); c.metric("Fitness",f"{28-result['conflicts']} / 28")
        left,right = st.columns([1,1])
        with left:
            fig = draw_chessboard(result["solution"]); st.pyplot(fig,width="stretch"); plt.close(fig)
        with right:
            st.write("**Queen positions (row for each column)**")
            st.code(str(result["solution"]))
            fig,ax = plt.subplots(figsize=(7,4))
            ax.plot(range(1,len(result["history"])+1),result["history"],color="#3157C8",linewidth=2.4)
            style_axis(ax,"Optimization progress","Iteration / generation","Number of conflicts")
            fig.tight_layout(); st.pyplot(fig,width="stretch"); plt.close(fig)
    st.divider()
    section_header("Compare both optimization algorithms","Both methods are run with the same comparison settings.")
    if st.button("Compare optimization algorithms",type="primary"):
        h = hill_climbing(30)
        g = genetic_algorithm(population_size=100,generations=200,mutation_rate=.10,seed=42)
        st.session_state.optimization_comparison = pd.DataFrame([
            {"Algorithm":"Hill Climbing","Success":"Yes" if h["success"] else "No","Conflicts":h["conflicts"],"Iterations":h["steps"],"Execution time (ms)":round(h["execution_time"],4)},
            {"Algorithm":"Genetic Algorithm","Success":"Yes" if g["success"] else "No","Conflicts":g["conflicts"],"Iterations":g["generations"],"Execution time (ms)":round(g["execution_time"],4)}
        ])
    if "optimization_comparison" in st.session_state:
        frame = st.session_state.optimization_comparison
        st.dataframe(frame,width="stretch",hide_index=True,row_height=46)
        fig,ax = plt.subplots(figsize=(8,4))
        ax.bar(frame["Algorithm"],frame["Conflicts"],color=["#3157C8","#0F8B8D"],width=.5)
        style_axis(ax,"Remaining conflicts by algorithm",ylabel="Conflicts")
        fig.tight_layout(); st.pyplot(fig,width="stretch"); plt.close(fig)
