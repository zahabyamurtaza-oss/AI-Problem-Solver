import time


WINNING_COMBINATIONS = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
]


def check_winner(board):

    for a, b, c in WINNING_COMBINATIONS:

        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return None


def get_available_moves(board):

    return [
        index for index in range(9)
        if board[index] == ""
    ]


def minimax(board, depth, is_maximizing, stats):

    stats["nodes"] += 1

    result = check_winner(board)

    if result == "O":
        return 10 - depth

    if result == "X":
        return depth - 10

    if result == "Draw":
        return 0

    if is_maximizing:

        best_score = float("-inf")

        for move in get_available_moves(board):

            board[move] = "O"

            score = minimax(
                board, depth + 1, False, stats
            )

            board[move] = ""

            best_score = max(best_score, score)

        return best_score

    else:

        best_score = float("inf")

        for move in get_available_moves(board):

            board[move] = "X"

            score = minimax(
                board, depth + 1, True, stats
            )

            board[move] = ""

            best_score = min(best_score, score)

        return best_score


def alpha_beta(
    board, depth, is_maximizing,
    alpha, beta, stats
):

    stats["nodes"] += 1

    result = check_winner(board)

    if result == "O":
        return 10 - depth

    if result == "X":
        return depth - 10

    if result == "Draw":
        return 0

    if is_maximizing:

        best_score = float("-inf")

        for move in get_available_moves(board):

            board[move] = "O"

            score = alpha_beta(
                board,
                depth + 1,
                False,
                alpha,
                beta,
                stats
            )

            board[move] = ""

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score

    else:

        best_score = float("inf")

        for move in get_available_moves(board):

            board[move] = "X"

            score = alpha_beta(
                board,
                depth + 1,
                True,
                alpha,
                beta,
                stats
            )

            board[move] = ""

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score


def find_best_move(board, algorithm="Minimax"):

    start_time = time.perf_counter()

    best_move = None
    best_score = float("-inf")
    stats = {"nodes": 0}

    for move in get_available_moves(board):

        board[move] = "O"

        if algorithm == "Alpha-Beta Pruning":

            score = alpha_beta(
                board,
                1,
                False,
                float("-inf"),
                float("inf"),
                stats
            )

        else:

            score = minimax(
                board,
                1,
                False,
                stats
            )

        board[move] = ""

        if score > best_score:
            best_score = score
            best_move = move

    elapsed_time = (
        time.perf_counter() - start_time
    ) * 1000

    return {
        "move": best_move,
        "score": best_score,
        "nodes_explored": stats["nodes"],
        "execution_time": elapsed_time
    }


def compare_game_algorithms(board):

    minimax_board = board.copy()
    alpha_beta_board = board.copy()

    minimax_result = find_best_move(
        minimax_board, "Minimax"
    )

    alpha_beta_result = find_best_move(
        alpha_beta_board, "Alpha-Beta Pruning"
    )

    return {
        "Minimax": minimax_result,
        "Alpha-Beta Pruning": alpha_beta_result
    }
