"""Day 17: move zeroes to the end, keeping order."""


def move_zeroes(nums: list[int]) -> list[int]:
    non_zero = [n for n in nums if n != 0]
    return non_zero + [0] * (len(nums) - len(non_zero))


if __name__ == "__main__":
    assert move_zeroes([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
    assert move_zeroes([0]) == [0]
    assert move_zeroes([1, 2, 3]) == [1, 2, 3]
    assert move_zeroes([]) == []
    print("all tests passed")
