"""Day 18: contains duplicate."""


def contains_duplicate(nums: list[int]) -> bool:
    return len(set(nums)) != len(nums)


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert contains_duplicate([]) is False
    print("all tests passed")
