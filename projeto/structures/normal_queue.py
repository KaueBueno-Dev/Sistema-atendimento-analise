from collections import deque
from typing import Any, Optional


class NormalQueue:
    def __init__(self) -> None:
        self._items: deque[Any] = deque()

    def enqueue(self, item: Any) -> None:
        self._items.append(item)

    def dequeue(self) -> Optional[Any]:
        if self.is_empty():
            return None
        return self._items.popleft()

    def peek(self) -> Optional[Any]:
        if self.is_empty():
            return None
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def to_list(self) -> list[Any]:
        return list(self._items)

    def remove_by_id(self, item_id: int) -> Optional[Any]:
        for item in list(self._items):
            if getattr(item, "id", None) == item_id:
                self._items.remove(item)
                return item
        return None

    def __len__(self) -> int:
        return len(self._items)
