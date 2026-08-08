from collections import deque
from pathlib import Path

from tree_viz import Node, draw_tree


def dfs_order(root: Node) -> list[Node]:
    """Обхід у глибину зі стеком (без рекурсії)."""
    if root is None:
        return []
    order = []
    stack = [root]
    visited: set[str] = set()

    while stack:
        node = stack.pop()
        if node.id in visited:
            continue
        visited.add(node.id)
        order.append(node)
        # Спочатку права, потім ліва — щоб ліва оброблялась першою
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return order


def bfs_order(root: Node) -> list[Node]:
    """Обхід у ширину з чергою."""
    if root is None:
        return []
    order = []
    queue = deque([root])
    visited: set[str] = set()

    while queue:
        node = queue.popleft()
        if node.id in visited:
            continue
        visited.add(node.id)
        order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return order


def color_gradient(n: int) -> list[str]:
    """Унікальні кольори від темного до світлого (hex RGB)."""
    if n <= 0:
        return []
    colors = []
    for i in range(n):
        t = i / (n - 1) if n > 1 else 0
        # Темний синій → світлий блакитний
        r = int(18 + t * (180 - 18))
        g = int(40 + t * (220 - 40))
        b = int(80 + t * (255 - 80))
        colors.append(f"#{r:02X}{g:02X}{b:02X}")
    return colors


def apply_colors(order: list[Node]) -> None:
    palette = color_gradient(len(order))
    for node, color in zip(order, palette):
        node.color = color


def build_sample_tree() -> Node:
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root


def run_task(*, show: bool = True) -> None:
    root_dfs = build_sample_tree()
    dfs_nodes = dfs_order(root_dfs)
    apply_colors(dfs_nodes)
    print("DFS порядок:", [n.val for n in dfs_nodes])
    print("DFS кольори:", [n.color for n in dfs_nodes])

    save_dfs = None if show else Path("output") / "dfs_traversal.png"
    path = draw_tree(root_dfs, title="DFS (стек)", show=show, save_path=save_dfs)
    if path is not None:
        print(f"Збережено: {path}")

    root_bfs = build_sample_tree()
    bfs_nodes = bfs_order(root_bfs)
    apply_colors(bfs_nodes)
    print("BFS порядок:", [n.val for n in bfs_nodes])
    print("BFS кольори:", [n.color for n in bfs_nodes])

    save_bfs = None if show else Path("output") / "bfs_traversal.png"
    path = draw_tree(root_bfs, title="BFS (черга)", show=show, save_path=save_bfs)
    if path is not None:
        print(f"Збережено: {path}")


if __name__ == "__main__":
    run_task()
