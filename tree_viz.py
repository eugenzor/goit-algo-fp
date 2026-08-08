"""Побудова та візуалізація бінарних дерев."""

import uuid
from pathlib import Path

import matplotlib
import networkx as nx


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(
    tree_root: Node,
    *,
    title: str | None = None,
    show: bool = True,
    save_path: str | Path | None = None,
) -> Path | None:
    if not show:
        matplotlib.use("Agg")

    import matplotlib.pyplot as plt

    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    if title:
        plt.title(title)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
    )

    out: Path | None = None
    if save_path is not None:
        out = Path(save_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(out, dpi=120, bbox_inches="tight")

    if show:
        plt.show()
    else:
        plt.close()

    return out


def heap_to_tree(heap: list, colors: dict[int, str] | None = None) -> Node | None:
    """Перетворює масив бінарної купи на дерево вузлів."""
    if not heap:
        return None

    nodes = []
    for i, value in enumerate(heap):
        color = "skyblue" if colors is None else colors.get(i, "skyblue")
        nodes.append(Node(value, color=color))

    for i, node in enumerate(nodes):
        left_i = 2 * i + 1
        right_i = 2 * i + 2
        if left_i < len(nodes):
            node.left = nodes[left_i]
        if right_i < len(nodes):
            node.right = nodes[right_i]

    return nodes[0]
