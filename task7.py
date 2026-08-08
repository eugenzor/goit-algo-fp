import random
from collections import Counter
from pathlib import Path

import matplotlib

ANALYTICAL = {
    2: 1 / 36,
    3: 2 / 36,
    4: 3 / 36,
    5: 4 / 36,
    6: 5 / 36,
    7: 6 / 36,
    8: 5 / 36,
    9: 4 / 36,
    10: 3 / 36,
    11: 2 / 36,
    12: 1 / 36,
}


def simulate_dice(n: int = 100_000, seed: int | None = 42) -> dict[int, int]:
    """Симуляція кидків двох кубиків; повертає лічильники сум."""
    rng = random.Random(seed)
    counts = Counter()
    for _ in range(n):
        total = rng.randint(1, 6) + rng.randint(1, 6)
        counts[total] += 1
    return {s: counts.get(s, 0) for s in range(2, 13)}


def probabilities(counts: dict[int, int], n: int) -> dict[int, float]:
    return {s: counts[s] / n for s in range(2, 13)}


def print_comparison_table(mc: dict[int, float], n: int) -> None:
    print(f"N = {n:,}".replace(",", " "))
    print(f"{'Сума':>4}  {'Монте-Карло':>12}  {'Аналітика':>12}  {'Різниця':>10}")
    for s in range(2, 13):
        mc_p = mc[s]
        an_p = ANALYTICAL[s]
        print(
            f"{s:>4}  {mc_p * 100:10.2f}%  {an_p * 100:10.2f}%  "
            f"{(mc_p - an_p) * 100:9.2f}%"
        )


def plot_probabilities(
    mc: dict[int, float],
    *,
    show: bool = True,
    save_path: str | Path | None = None,
) -> Path | None:
    if not show:
        matplotlib.use("Agg")

    import matplotlib.pyplot as plt

    sums = list(range(2, 13))
    mc_vals = [mc[s] * 100 for s in sums]
    an_vals = [ANALYTICAL[s] * 100 for s in sums]

    x = range(len(sums))
    width = 0.35
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar([i - width / 2 for i in x], mc_vals, width, label="Монте-Карло")
    ax.bar([i + width / 2 for i in x], an_vals, width, label="Аналітика")
    ax.set_xticks(list(x))
    ax.set_xticklabels([str(s) for s in sums])
    ax.set_xlabel("Сума")
    ax.set_ylabel("Ймовірність, %")
    ax.set_title("Ймовірності сум двох кубиків")
    ax.legend()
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


def run_task(n: int = 100_000, *, show: bool = True) -> None:
    counts = simulate_dice(n)
    mc = probabilities(counts, n)
    print_comparison_table(mc, n)

    save_path = None if show else Path("output") / "dice_monte_carlo.png"
    path = plot_probabilities(mc, show=show, save_path=save_path)
    if path is not None:
        print(f"Збережено: {path}")


if __name__ == "__main__":
    run_task()
