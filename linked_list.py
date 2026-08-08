"""Однозв'язний список та операції над ним."""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def from_list(values: list) -> Node | None:
    """Будує однозв'язний список зі звичайного Python-списку."""
    head = None
    tail = None
    for value in values:
        node = Node(value)
        if head is None:
            head = tail = node
        else:
            tail.next = node
            tail = node
    return head


def to_list(head: Node | None) -> list:
    result = []
    current = head
    while current:
        result.append(current.data)
        current = current.next
    return result


def print_list(head: Node | None) -> None:
    print(" -> ".join(str(v) for v in to_list(head)) if head else "(порожній)")


def reverse_list(head: Node | None) -> Node | None:
    # Реверс зміною посилань next (три вказівники)
    prev = None
    current = head
    while current:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev


def merge_sorted(left: Node | None, right: Node | None) -> Node | None:
    """Об'єднує два відсортовані списки в один відсортований."""
    dummy = Node(0)
    tail = dummy

    while left and right:
        if left.data <= right.data:
            tail.next = left
            left = left.next
        else:
            tail.next = right
            right = right.next
        tail = tail.next

    tail.next = left or right
    return dummy.next


def _split(head: Node) -> tuple[Node, Node | None]:
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    mid = slow.next
    slow.next = None
    return head, mid


def sort_list(head: Node | None) -> Node | None:
    """Сортування злиттям однозв'язного списку."""
    if head is None or head.next is None:
        return head

    left, right = _split(head)
    left = sort_list(left)
    right = sort_list(right)
    return merge_sorted(left, right)
