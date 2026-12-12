"""Day 11: merge two sorted lists.

Merge two ascending lists into one ascending list.
"""


def merge_sorted(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    out.extend(a[i:])
    out.extend(b[j:])
    return out


if __name__ == "__main__":
    assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert merge_sorted([], [1, 2]) == [1, 2]
    assert merge_sorted([1, 2], []) == [1, 2]
    assert merge_sorted([], []) == []
    assert merge_sorted([1, 1, 2], [1, 3]) == [1, 1, 1, 2, 3]
    print(merge_sorted([1, 3, 5], [2, 4, 6]))
