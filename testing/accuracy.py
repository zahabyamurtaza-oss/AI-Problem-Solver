import numpy as np
import skfuzzy as fuzz

from fuzzy_logic.fuzzy_algorithms import RULES, calculate_priority
from game.game_algorithms import check_winner, find_best_move, get_available_moves
from optimization.optimization_algorithms import genetic_algorithm, hill_climbing

# Expected decisions chosen by hand (our own judgement of each case)
FUZZY_CASES = [(0, 0, "Low"), (1, 2, "Low"), (5, 0, "Low"), (5, 5, "Medium"), (2, 9, "Medium"),
               (9, 2, "Medium"), (8, 9, "High"), (9, 8, "High"), (5, 10, "High"), (10, 10, "High")]


def game_record():
    """Play the AI against every possible sequence of human moves."""
    cache, record = {}, {"AI wins": 0, "Draws": 0, "AI losses": 0}
    key = {"O": "AI wins", "Draw": "Draws", "X": "AI losses"}

    def play(board):
        for move in get_available_moves(board):
            nxt = board.copy(); nxt[move] = "X"
            result = check_winner(nxt)
            if not result:
                state = tuple(nxt)
                if state not in cache:
                    cache[state] = find_best_move(nxt.copy(), "Alpha-Beta Pruning")["move"]
                nxt[cache[state]] = "O"
                result = check_winner(nxt)
            if result:
                record[key[result]] += 1
            else:
                play(nxt)

    play([""] * 9)
    return record


def skfuzzy_score(urgency, importance):
    """Independent Mamdani inference with scikit-fuzzy, used to validate our code."""
    x = np.linspace(0, 10, 101)
    sets = {"Low": fuzz.trimf(x, [0, 0, 5]), "Medium": fuzz.trimf(x, [0, 5, 10]), "High": fuzz.trimf(x, [5, 10, 10])}
    total = np.zeros_like(x)
    for u, i, out in RULES:
        strength = min(fuzz.interp_membership(x, sets[u], urgency), fuzz.interp_membership(x, sets[i], importance))
        total = np.fmax(total, np.fmin(strength, sets[out]))
    return fuzz.defuzz(x, total, "centroid")


def run_accuracy(runs=100):
    record = game_record()
    fuzzy = []
    for u, i, expected in FUZZY_CASES:
        result = calculate_priority(u, i)
        fuzzy.append({"Urgency": u, "Importance": i, "Expected": expected,
                      "Got": result["category"].split()[0], "Score": result["priority_score"],
                      "scikit-fuzzy score": round(float(skfuzzy_score(u, i)), 2),
                      "Correct": "Yes" if result["category"].startswith(expected) else "No"})
    hill = sum(hill_climbing(30)["success"] for _ in range(runs))
    genetic = sum(genetic_algorithm(seed=s)["success"] for s in range(runs))
    return {
        "Tic-Tac-Toe AI against every human strategy": [record],
        f"Fuzzy decisions: {sum(r['Correct'] == 'Yes' for r in fuzzy)} of {len(fuzzy)} match the expected category": fuzzy,
        f"8-Queens success rate over {runs} runs": [
            {"Algorithm": "Hill Climbing", "Success rate (%)": round(100 * hill / runs, 1)},
            {"Algorithm": "Genetic Algorithm", "Success rate (%)": round(100 * genetic / runs, 1)}],
    }
