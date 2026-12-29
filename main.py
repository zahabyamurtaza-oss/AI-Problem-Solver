import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from ui_theme import apply_app_style, page_header, section_header, style_axis
from game.game_page import show_game_page
from search.search_page import show_search_page
from fuzzy_logic.fuzzy_page import show_fuzzy_page
from testing.performance_page import show_performance_page
from optimization.optimization_page import show_optimization_page
from search.puzzle_page import show_puzzle_page
from agents.intelligent_agents import (
    GridWorld, SimpleReflexAgent, GoalBasedAgent, LearningAgent, evaluate_agent
)

st.set_page_config(page_title="AI Problem Solver", page_icon="🤖", layout="wide", initial_sidebar_state="expanded")
apply_app_style()

st.sidebar.markdown("""
<div style="padding:14px 5px 20px">
  <div style="font-size:1.65rem;font-weight:850;color:#FFFFFF;letter-spacing:-.03em">AI PROBLEM SOLVER</div>
  <div style="font-size:.78rem;color:#C5D5EE;letter-spacing:.12em;margin-top:4px">INTERACTIVE SIMULATOR</div>
</div>
""", unsafe_allow_html=True)
st.sidebar.markdown("<div style='font-size:.76rem;font-weight:800;letter-spacing:.12em;color:#AFC4E3;margin-bottom:8px'>MODULE NAVIGATION</div>", unsafe_allow_html=True)
module = st.sidebar.radio("Select a module", [
    "Dashboard", "Intelligent Agents", "Search Algorithms", "8-Puzzle", "Game Playing",
    "Optimization", "Fuzzy Logic", "Performance Evaluation"
], label_visibility="collapsed")
st.sidebar.divider()
st.sidebar.caption("Artificial Intelligence CCP")
st.sidebar.caption("Iqra University · 2026–2027")

if module == "Dashboard":
    st.markdown("""
    <div class="hero-panel">
      <div class="hero-kicker">Artificial Intelligence · Interactive Learning Environment</div>
      <div class="hero-title">AI Problem Solver</div>
      <p class="hero-copy">An interactive simulator for exploring intelligent agents, search strategies,
      game-playing decisions, optimization methods and fuzzy decision-making.</p>
    </div>
    """, unsafe_allow_html=True)
    metrics = st.columns(4)
    metrics[0].metric("AI modules", "7")
    metrics[1].metric("Search algorithms", "7")
    metrics[2].metric("Game algorithms", "2")
    metrics[3].metric("Optimization methods", "2")
    section_header("Explore the simulator", "Choose a module from the navigation panel to open its interactive workspace.")
    cards = [
        ("🤖", "Intelligent Agents", "Simple reflex, goal-based and Q-learning agents in a grid environment."),
        ("🧭", "Search Algorithms", "Seven uninformed and informed search strategies with path comparisons."),
        ("🎮", "Game Playing", "Play Tic-Tac-Toe against Minimax and Alpha-Beta Pruning."),
        ("♛", "Optimization", "Solve the 8-Queens problem using Hill Climbing and Genetic Algorithm."),
        ("〰️", "Fuzzy Logic", "Explore fuzzy sets, membership functions, rules and decisions."),
        ("📈", "Performance Evaluation", "Run automated tests and review measured algorithm performance.")
    ]
    for start in range(0, len(cards), 3):
        cols = st.columns(3)
        for col, (icon, title, desc) in zip(cols, cards[start:start+3]):
            with col:
                st.markdown(f'<div class="module-card"><div class="module-icon">{icon}</div><div class="module-title">{title}</div><div class="module-desc">{desc}</div></div>', unsafe_allow_html=True)
    with st.expander("About artificial intelligence: definition, scope, history, applications"):
        st.markdown("""
**Definition:** AI builds agents that perceive their environment and act to achieve goals.
**Scope:** search, game playing, reasoning under uncertainty, optimisation, learning, language and vision.
**History:** 1950 Turing test · 1956 Dartmouth workshop · 1970s–80s expert systems and AI winters ·
1997 Deep Blue · 2012 deep learning breakthrough · 2016 AlphaGo · 2020s generative AI.
**Applications:** medical diagnosis, navigation, recommendations, fraud detection, robotics, virtual assistants.
""")
    section_header("AI techniques included")
    st.markdown("""
    **Intelligent agents:** Simple Reflex · Goal-Based · Learning (Q-Learning)  
    **Search:** BFS · UCS · DFS · DLS · IDS · Greedy Best-First · A*  
    **Game playing:** Minimax · Alpha-Beta Pruning  
    **Optimization:** Hill Climbing · Genetic Algorithm  
    **Fuzzy logic:** Fuzzification · IF–THEN Rules · Aggregation · Defuzzification
    """)

elif module == "Intelligent Agents":
    page_header("Intelligent Agents", "Observe how different agent designs act in a shared 5 × 5 grid environment.")
    agent_type = st.selectbox("Choose an agent", ["Simple Reflex Agent", "Goal-Based Agent", "Learning Agent"])
    descriptions = {
        "Simple Reflex Agent": "Uses current observations and fixed condition–action rules.",
        "Goal-Based Agent": "Selects actions according to the goal and visited states.",
        "Learning Agent": "Uses Q-learning to improve decisions through experience."
    }
    st.info(descriptions[agent_type])
    with st.expander("Agent structure and environment properties"):
        st.markdown("""
        **Agent structure:** Sensors observe the current position; percepts describe the state;
        the agent program selects an action; actuators perform the movement.

        **Environment:** Fully observable, deterministic, discrete, static, single-agent and sequential.

        **Rational agent:** Selects actions expected to maximize its performance measure.
        """)
    environment = GridWorld()
    section_header("Grid environment", "S = Start · G = Goal · # = Obstacle · A = Agent path")
    if agent_type == "Learning Agent":
        episodes = st.slider("Training episodes", 500, 5000, 2000, 500)
        if st.button("Train Learning Agent", type="primary"):
            learning_agent = LearningAgent()
            rewards = learning_agent.train(environment, episodes)
            st.session_state.learning_agent = learning_agent
            st.session_state.training_rewards = rewards
            st.success("Learning agent trained successfully.")
        if "training_rewards" in st.session_state:
            fig, ax = plt.subplots(figsize=(9, 3.6))
            ax.plot(pd.Series(st.session_state.training_rewards).rolling(50, min_periods=1).mean(), color="#3157C8", linewidth=2)
            style_axis(ax, "Learning curve (50-episode average reward)", "Episode", "Reward")
            fig.tight_layout()
            st.pyplot(fig, width="stretch")
            plt.close(fig)
    if st.button("Run Agent", type="primary"):
        if agent_type == "Simple Reflex Agent":
            agent = SimpleReflexAgent()
            path = agent.run(environment)
        elif agent_type == "Goal-Based Agent":
            agent = GoalBasedAgent()
            path = agent.run(environment)
        else:
            if "learning_agent" not in st.session_state:
                st.warning("Train the Learning Agent before running it.")
                st.stop()
            agent = st.session_state.learning_agent
            path = agent.run(environment)
        st.session_state.agent_path = path
        st.session_state.agent_results = evaluate_agent(environment, path)
        st.session_state.agent_type = agent_type
    if "agent_path" in st.session_state and st.session_state.agent_type == agent_type:
        path = st.session_state.agent_path
        results = st.session_state.agent_results
        grid = []
        for r in range(environment.rows):
            row = []
            for c in range(environment.cols):
                pos = (r, c)
                if pos == environment.start: symbol = "S"
                elif pos == environment.goal: symbol = "G"
                elif pos in environment.obstacles: symbol = "#"
                elif pos in path: symbol = "A"
                else: symbol = "·"
                row.append(symbol)
            grid.append(row)
        section_header("Agent path visualization")
        st.dataframe(pd.DataFrame(grid, columns=["0", "1", "2", "3", "4"]), width="stretch", hide_index=True, row_height=48)
        section_header("Performance results")
        c1, c2, c3 = st.columns(3)
        c1.metric("Steps taken", results["Steps Taken"])
        c2.metric("Goal reached", "Yes" if results["Goal Reached"] else "No")
        c3.metric("Solution quality", results["Solution Quality"])
        st.write("**Path followed:**", " → ".join(map(str, path)))
        st.info(results["Efficiency"])

elif module == "Search Algorithms":
    show_search_page()
elif module == "8-Puzzle":
    show_puzzle_page()
elif module == "Game Playing":
    show_game_page()
elif module == "Optimization":
    show_optimization_page()
elif module == "Fuzzy Logic":
    show_fuzzy_page()
elif module == "Performance Evaluation":
    show_performance_page()

st.divider()
st.caption("Artificial Intelligence CCP · Iqra University · 2026–2027")
