"""Day 4 — Bubble sort.

Sort a list of numbers in ascending order by repeatedly swapping
adjacent elements that are out of order.
"""


def bubble_sort(values):
    result = list(values)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    sample = [5, 2, 9, 1, 7, 3]
    print(sample, "->", bubble_sort(sample))


if __name__ == "__main__":
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert bubble_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([2, 2, 1]) == [1, 2, 2]
    main()
