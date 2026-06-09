from typing import Any, Optional

from structures.normal_queue import NormalQueue


class PriorityQueue:
    def __init__(self) -> None:
        self._queue = NormalQueue()

    def enqueue(self, item: Any) -> None:
        self._queue.enqueue(item)

    def dequeue(self) -> Optional[Any]:
        return self._queue.dequeue()

    def peek(self) -> Optional[Any]:
        return self._queue.peek()

    def is_empty(self) -> bool:
        return self._queue.is_empty()

    def to_list(self) -> list[Any]:
        return self._queue.to_list()

    def remove_by_id(self, item_id: int) -> Optional[Any]:
        return self._queue.remove_by_id(item_id)

    def __len__(self) -> int:
        return len(self._queue)
