from game.game_algorithms import check_winner, get_available_moves
from visual import draw_tree


def draw_game_tree(board):
    """Full Minimax tree for O to move (three plies), marking Alpha-Beta cuts."""
    parents, labels, colors = [], [], []

    def visit(b, parent, maximizing, alpha, beta, depth, pruned):
        index = len(parents)
        parents.append(parent); labels.append(""); colors.append("")
        result = check_winner(b)
        if result:
            value = {"O": 10 - depth, "X": depth - 10, "Draw": 0}[result]
        else:
            values, seen, cut = [], [], False
            for move in get_available_moves(b):
                b[move] = "O" if maximizing else "X"
                # The playing code does not share alpha-beta bounds between root moves.
                v = visit(b, index, not maximizing, alpha, beta, depth + 1, pruned or cut)
                b[move] = ""
                values.append(v)
                if not cut and depth > 0:
                    seen.append(v)
                    if maximizing: alpha = max(alpha, max(seen))
                    else: beta = min(beta, min(seen))
                    cut = beta <= alpha
            value = max(values) if maximizing else min(values)
        if depth <= 3:
            cells = [c or "." for c in b]
            rows = "\n".join("".join(cells[i:i + 3]) for i in (0, 3, 6))
            labels[index] = f"{rows}\n{value:+d}"
            colors[index] = "#D5D9E0" if pruned else ("#DCE6FF" if maximizing else "#FFF0D6")
        return value

    visit(board.copy(), None, True, float("-inf"), float("inf"), 0, False)
    depth_of = []
    for p in parents:
        depth_of.append(0 if p is None else depth_of[p] + 1)
    keep = [i for i, d in enumerate(depth_of) if d <= 3]
    new = {old: i for i, old in enumerate(keep)}
    return draw_tree([None if parents[i] is None else new[parents[i]] for i in keep],
                     [labels[i] for i in keep], [colors[i] for i in keep],
                     "Blue: AI (max) to move   Orange: human (min) to move")
