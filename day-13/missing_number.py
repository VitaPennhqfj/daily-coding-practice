"""Day 13: missing number.

Given a list containing n distinct numbers from 0..n with one
missing, find the missing one. The expected sum 0+1+...+n minus
the actual sum is the gap, in one pass.
"""


def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)


if __name__ == "__main__":
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([0, 1]) == 2
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert missing_number([0]) == 1
    assert missing_number([1]) == 0
    assert missing_number([]) == 0
    print(missing_number([3, 0, 1]))
