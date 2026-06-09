from typing import Any, Callable


def merge_sort(items: list[Any], key: Callable[[Any], Any]) -> list[Any]:
    if len(items) <= 1:
        return items[:]

    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)
    return _merge(left, right, key)


def _merge(
    left: list[Any],
    right: list[Any],
    key: Callable[[Any], Any],
) -> list[Any]:
    ordered = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            ordered.append(left[i])
            i += 1
        else:
            ordered.append(right[j])
            j += 1

    ordered.extend(left[i:])
    ordered.extend(right[j:])
    return ordered
