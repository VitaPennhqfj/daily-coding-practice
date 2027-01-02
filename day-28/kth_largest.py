"""Day 28: kth largest element (heap of size k)."""

import heapq


def kth_largest(nums: list[int], k: int) -> int:
    return heapq.nlargest(k, nums)[-1]


if __name__ == "__main__":
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert kth_largest([1], 1) == 1
    print("all tests passed")
