from typing import Any, Optional


class Stack:
    def __init__(self) -> None:
        self._items: list[Any] = []

    def push(self, item: Any) -> None:
        self._items.append(item)

    def pop(self) -> Optional[Any]:
        if self.is_empty():
            return None
        return self._items.pop()

    def peek(self) -> Optional[Any]:
        if self.is_empty():
            return None
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)
