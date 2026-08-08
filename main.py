import matplotlib

# Без інтерактивних вікон: усі графіки з main зберігаються у файли
matplotlib.use("Agg")

from task1 import run_task as run_task1
from task2 import run_task as run_task2
from task3 import run_task as run_task3
from task4 import run_task as run_task4
from task5 import run_task as run_task5
from task6 import run_task as run_task6
from task7 import run_task as run_task7


def main() -> None:
    print("Task 1 — Однозв'язний список")
    run_task1()

    print("\n\nTask 2 — Дерево Піфагора")
    run_task2(depth=7, show=False)

    print("\n\nTask 3 — Алгоритм Дейкстри")
    run_task3()

    print("\n\nTask 4 — Візуалізація купи")
    run_task4(show=False)

    print("\n\nTask 5 — DFS / BFS")
    run_task5(show=False)

    print("\n\nTask 6 — Жадібний алгоритм і ДП")
    run_task6()

    print("\n\nTask 7 — Монте-Карло (кубики)")
    run_task7(show=False)


if __name__ == "__main__":
    main()
