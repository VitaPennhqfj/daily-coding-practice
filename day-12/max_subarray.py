"""Day 12: Maximum subarray (Kadane's algorithm).

Find the largest sum of any contiguous subarray in one pass:
keep the best sum ending at the current position; either extend
the previous subarray or start fresh at the current value.
"""


def max_subarray(nums):
    if not nums:
        raise ValueError("nums must not be empty")
    best = current = nums[0]
    for value in nums[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


if __name__ == "__main__":
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4, -1, 2, 1]
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-3, -1, -2]) == -1  # all negative: largest single value
    assert max_subarray([2, -1, 2]) == 3
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
