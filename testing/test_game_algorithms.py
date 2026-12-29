from game.game_algorithms import (
    check_winner,
    find_best_move,
    compare_game_algorithms
)


def test_game_algorithms():

    print("\n========== GAME ALGORITHM TESTING ==========\n")

    # Test 1: Check winner detection
    board = [
        "X", "X", "X",
        "O", "O", "",
        "", "", ""
    ]

    assert check_winner(board) == "X"
    print("Test 1: Winner detection - PASSED")

    # Test 2: Check draw detection
    board = [
        "X", "O", "X",
        "X", "O", "O",
        "O", "X", "X"
    ]

    assert check_winner(board) == "Draw"
    print("Test 2: Draw detection - PASSED")

    # Test 3: AI should choose a winning move
    board = [
        "O", "O", "",
        "X", "X", "",
        "", "", ""
    ]

    for algorithm in ["Minimax", "Alpha-Beta Pruning"]:

        result = find_best_move(board.copy(), algorithm)

        assert result["move"] == 2

        print(
            f"Test 3: {algorithm} winning move - PASSED"
        )

    # Test 4: AI should block the opponent
    board = [
        "X", "X", "",
        "O", "", "",
        "", "", ""
    ]

    for algorithm in ["Minimax", "Alpha-Beta Pruning"]:

        result = find_best_move(board.copy(), algorithm)

        assert result["move"] == 2

        print(
            f"Test 4: {algorithm} blocking move - PASSED"
        )

    # Test 5: Compare both algorithms
    board = [""] * 9

    results = compare_game_algorithms(board)

    assert (
        results["Minimax"]["move"]
        == results["Alpha-Beta Pruning"]["move"]
    )

    print("Test 5: Algorithm comparison - PASSED")

    for name, result in results.items():

        print("\nAlgorithm:", name)
        print("Selected Move:", result["move"])
        print("Nodes Explored:", result["nodes_explored"])
        print(
            "Execution Time:",
            round(result["execution_time"], 4),
            "ms"
        )

    print("\nAll game algorithm tests completed successfully!")


if __name__ == "__main__":
    test_game_algorithms()
