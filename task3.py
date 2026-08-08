import heapq


def build_demo_graph() -> dict[str, list[tuple[str, int]]]:
    """Зважений граф із невід'ємними вагами."""
    return {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 1), ("D", 5)],
        "C": [("D", 8), ("E", 10)],
        "D": [("E", 2), ("F", 6)],
        "E": [("F", 3)],
        "F": [],
    }


def dijkstra(
    graph: dict[str, list[tuple[str, int]]], start: str
) -> tuple[dict[str, float], dict[str, str | None]]:
    """Найкоротші шляхи від start; вибір вершини через бінарну купу."""
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0
    previous: dict[str, str | None] = {vertex: None for vertex in graph}

    heap: list[tuple[float, str]] = [(0, start)]

    while heap:
        dist, vertex = heapq.heappop(heap)
        # Ігноруємо застарілий запис у купі
        if dist > distances[vertex]:
            continue

        for neighbor, weight in graph[vertex]:
            candidate = dist + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = vertex
                heapq.heappush(heap, (candidate, neighbor))

    return distances, previous


def reconstruct_path(
    previous: dict[str, str | None], start: str, end: str
) -> list[str]:
    if previous.get(end) is None and end != start:
        return []
    path = []
    current: str | None = end
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path if path and path[0] == start else []


def run_task() -> None:
    graph = build_demo_graph()
    start = "A"
    distances, previous = dijkstra(graph, start)

    print("Граф (списки суміжності):")
    for vertex, edges in graph.items():
        print(f"  {vertex}: {edges}")

    print(f"\nНайкоротші відстані від {start}:")
    for vertex in sorted(distances):
        dist = distances[vertex]
        path = reconstruct_path(previous, start, vertex)
        path_str = " -> ".join(path) if path else "(недосяжна)"
        dist_str = str(dist) if dist != float("inf") else "∞"
        print(f"  {start} → {vertex}: {dist_str}  [{path_str}]")


if __name__ == "__main__":
    run_task()
