from typing import Any, Optional


def binary_search_by_id(items: list[Any], target_id: int) -> Optional[Any]:
    left = 0
    right = len(items) - 1

    while left <= right:
        middle = (left + right) // 2
        current_id = items[middle].id

        if current_id == target_id:
            return items[middle]
        if current_id < target_id:
            left = middle + 1
        else:
            right = middle - 1

    return None
