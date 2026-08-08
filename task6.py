ITEMS = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items: dict, budget: int) -> list[str]:
    """Жадібний вибір: максимізуємо calories/cost у межах бюджету (0/1)."""
    ranked = sorted(
        items.items(),
        key=lambda pair: pair[1]["calories"] / pair[1]["cost"],
        reverse=True,
    )

    chosen = []
    remaining = budget
    for name, info in ranked:
        if info["cost"] <= remaining:
            chosen.append(name)
            remaining -= info["cost"]
    return chosen


def dynamic_programming(items: dict, budget: int) -> list[str]:
    """ДП: оптимальний набір страв з максимальною калорійністю (0/1)."""
    names = list(items.keys())
    n = len(names)

    # dp[i][w] — макс. калорії, використовуючи перші i страв і бюджет w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost = items[names[i - 1]]["cost"]
        cal = items[names[i - 1]]["calories"]
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + cal)

    # Відновлення набору
    chosen = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name = names[i - 1]
            chosen.append(name)
            w -= items[name]["cost"]

    chosen.reverse()
    return chosen


def summarize(selection: list[str], items: dict) -> tuple[int, int]:
    cost = sum(items[name]["cost"] for name in selection)
    calories = sum(items[name]["calories"] for name in selection)
    return cost, calories


def run_task() -> None:
    budgets = [50, 100, 60]
    print("Каталог страв:")
    for name, info in ITEMS.items():
        ratio = info["calories"] / info["cost"]
        print(
            f"  {name}: cost={info['cost']}, calories={info['calories']}, "
            f"ratio={ratio:.2f}"
        )

    for budget in budgets:
        greedy = greedy_algorithm(ITEMS, budget)
        dp = dynamic_programming(ITEMS, budget)
        g_cost, g_cal = summarize(greedy, ITEMS)
        d_cost, d_cal = summarize(dp, ITEMS)

        print(f"\nБюджет: {budget}")
        print(f"  Жадібний: {greedy} (cost={g_cost}, calories={g_cal})")
        print(f"  ДП:       {dp} (cost={d_cost}, calories={d_cal})")


if __name__ == "__main__":
    run_task()
