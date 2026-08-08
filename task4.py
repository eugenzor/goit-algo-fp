from pathlib import Path

from tree_viz import draw_tree, heap_to_tree


def run_task(*, show: bool = True) -> None:
    # Бінарна мін-купа у вигляді масиву
    heap = [0, 4, 1, 5, 10, 3]
    print(f"Масив купи: {heap}")

    root = heap_to_tree(heap)
    save_path = None if show else Path("output") / "heap_tree.png"
    path = draw_tree(
        root, title="Візуалізація бінарної купи", show=show, save_path=save_path
    )
    if path is not None:
        print(f"Збережено: {path}")


if __name__ == "__main__":
    run_task()
