"""Day 8 — Two sum with a hash map.

Given a list of numbers and a target, return the indices of the
two numbers that add up to the target. Use a dictionary to remember
values already seen, so the scan is a single pass.
"""


def two_sum(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        need = target - value
        if need in seen:
            return [seen[need], i]
        seen[value] = i
    return []


def main() -> None:
    print(two_sum([2, 7, 11, 15], 9))


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2, 3], 7) == []
    assert two_sum([], 0) == []
    main()
