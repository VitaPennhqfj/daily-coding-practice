"""Day 19: single number (every other element appears twice)."""


def single_number(nums: list[int]) -> int:
    result = 0
    for n in nums:
        result ^= n
    return result


if __name__ == "__main__":
    assert single_number([2, 2, 1]) == 1
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([1]) == 1
    print("all tests passed")
