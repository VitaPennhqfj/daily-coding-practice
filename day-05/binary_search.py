"""Day 5 — Binary search.

Find the index of a target in a sorted list, or -1 if it is absent.
Halve the search range each step, so it runs in O(log n) time.
"""


def binary_search(values, target):
    lo, hi = 0, len(values) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def main() -> None:
    numbers = [1, 3, 5, 7, 9, 11, 13]
    for target in (7, 1, 13, 4):
        print(f"{target}: {binary_search(numbers, target)}")


if __name__ == "__main__":
    assert binary_search([], 1) == -1
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 7) == 3
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 1) == 0
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 13) == 6
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 4) == -1
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 0) == -1
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 14) == -1
    main()
