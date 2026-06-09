from typing import Any, Callable, Optional


class Node:
    def __init__(self, value: Any) -> None:
        self.value = value
        self.next: Optional["Node"] = None


class LinkedList:
    def __init__(self) -> None:
        self.head: Optional[Node] = None

    def append(self, value: Any) -> None:
        node = Node(value)
        if self.head is None:
            self.head = node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def find(self, predicate: Callable[[Any], bool]) -> Optional[Any]:
        current = self.head
        while current is not None:
            if predicate(current.value):
                return current.value
            current = current.next
        return None

    def remove(self, predicate: Callable[[Any], bool]) -> Optional[Any]:
        current = self.head
        previous: Optional[Node] = None

        while current is not None:
            if predicate(current.value):
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return current.value

            previous = current
            current = current.next

        return None

    def to_list(self) -> list[Any]:
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values
