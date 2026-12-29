"""Shared tree drawing using NetworkX."""
import matplotlib.pyplot as plt
import networkx as nx


def draw_tree(parents, labels, colors, title, font=8):
    """parents[i] is the parent index of node i (None for the root)."""
    graph = nx.DiGraph()
    graph.add_nodes_from(range(len(parents)))
    graph.add_edges_from((p, i) for i, p in enumerate(parents) if p is not None)
    pos, leaf = {}, itertools_count()

    def place(node, depth):
        kids = list(graph.successors(node))
        xs = [place(k, depth + 1) for k in kids]
        x = sum(xs) / len(xs) if xs else next(leaf)
        pos[node] = (x, -depth)
        return x

    place(0, 0)
    width = max(x for x, _ in pos.values()) + 1
    fig, ax = plt.subplots(figsize=(max(9, width * 0.75), 6))
    nx.draw_networkx_edges(graph, pos, ax=ax, arrows=False, edge_color="#9AAAC2")
    for node, (x, y) in pos.items():
        ax.text(x, y, labels[node], ha="center", va="center", fontsize=font, family="monospace",
                bbox=dict(boxstyle="round", fc=colors[node], ec="#52627A"))
    ax.set_title(title, fontweight="bold", color="#17243A")
    ax.margins(0.06, 0.1)
    ax.axis("off")
    fig.tight_layout()
    return fig


def itertools_count():
    n = 0
    while True:
        yield n
        n += 1
