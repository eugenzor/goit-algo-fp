import math
from pathlib import Path

import matplotlib

# Геометрія фрактала (з JSON у task.md)
INITIAL_X = 0.0
INITIAL_Y = 0.0
INITIAL_ANGLE = 90.0
INITIAL_LENGTH = 160.0
CHILD_SCALE = 0.70710678
LEFT_ROTATION = 45.0
RIGHT_ROTATION = -45.0
LINE_COLOR = "crimson"
LINE_WIDTH = 2


def build_segments(
    x: float,
    y: float,
    length: float,
    angle: float,
    depth: int,
    segments: list[tuple[tuple[float, float], tuple[float, float]]] | None = None,
) -> list[tuple[tuple[float, float], tuple[float, float]]]:
    """Рекурсивно збирає відрізки дерева Піфагора."""
    if segments is None:
        segments = []
    if depth < 0:
        return segments

    rad = math.radians(angle)
    x2 = x + length * math.cos(rad)
    y2 = y + length * math.sin(rad)
    segments.append(((x, y), (x2, y2)))

    if depth == 0:
        return segments

    child_length = length * CHILD_SCALE
    # Однакова логіка для лівої та правої гілки
    for rotation in (LEFT_ROTATION, RIGHT_ROTATION):
        build_segments(x2, y2, child_length, angle + rotation, depth - 1, segments)
    return segments


def draw_pythagoras_tree(
    depth: int,
    *,
    show: bool = True,
    save_path: str | Path | None = None,
) -> Path | None:
    if not show:
        matplotlib.use("Agg")

    import matplotlib.pyplot as plt

    segments = build_segments(
        INITIAL_X, INITIAL_Y, INITIAL_LENGTH, INITIAL_ANGLE, depth
    )

    fig, ax = plt.subplots(figsize=(8, 8))
    for (x1, y1), (x2, y2) in segments:
        ax.plot([x1, x2], [y1, y2], color=LINE_COLOR, linewidth=LINE_WIDTH)

    ax.set_aspect("equal", adjustable="datalim")
    ax.axis("off")
    fig.patch.set_facecolor("white")
    ax.autoscale()
    # Невеликий запас навколо дерева
    ax.margins(0.05)
    fig.tight_layout()

    out: Path | None = None
    if save_path is not None:
        out = Path(save_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out, dpi=120, bbox_inches="tight")

    if show:
        plt.show()
    else:
        plt.close(fig)

    return out


def get_depth() -> int:
    while True:
        try:
            depth = int(input("Вкажіть рівень рекурсії (0–12): "))
            if depth < 0:
                print("Рівень має бути невід'ємним числом.")
                continue
            if depth > 12:
                print("Рекомендований максимум — 12. Введіть менше значення.")
                continue
            return depth
        except ValueError:
            print("Введіть ціле число.")


def run_task(depth: int | None = None, *, show: bool = True) -> None:
    if depth is None:
        depth = get_depth() if show else 7

    print(f"Дерево Піфагора, рівень рекурсії: {depth}")
    save_path = None if show else Path("output") / f"pythagoras_depth_{depth}.png"
    path = draw_pythagoras_tree(depth, show=show, save_path=save_path)
    if path is not None:
        print(f"Збережено: {path}")


if __name__ == "__main__":
    run_task()
