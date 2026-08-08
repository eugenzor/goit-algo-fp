from linked_list import (
    from_list,
    merge_sorted,
    print_list,
    reverse_list,
    sort_list,
    to_list,
)


def run_task() -> None:
    values = [4, 1, 3, 2, 5]
    head = from_list(values)
    print("Початковий список:")
    print_list(head)

    reversed_head = reverse_list(from_list(values))
    print("Після реверсу:")
    print_list(reversed_head)
    assert to_list(reversed_head) == [5, 2, 3, 1, 4]

    sorted_head = sort_list(from_list(values))
    print("Після сортування:")
    print_list(sorted_head)
    assert to_list(sorted_head) == [1, 2, 3, 4, 5]

    a = from_list([1, 3, 5])
    b = from_list([2, 4, 6])
    merged = merge_sorted(a, b)
    print("Злиття [1, 3, 5] і [2, 4, 6]:")
    print_list(merged)
    assert to_list(merged) == [1, 2, 3, 4, 5, 6]

    print("Порожній реверс:", to_list(reverse_list(None)))
    print("Злиття з порожнім:", to_list(merge_sorted(None, from_list([1, 2]))))


if __name__ == "__main__":
    run_task()
