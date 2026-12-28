"""Day 24: reverse string in place."""


def reverse_string(chars: list[str]) -> list[str]:
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return chars


if __name__ == "__main__":
    assert reverse_string(list("hello")) == list("olleh")
    assert reverse_string(list("ab")) == list("ba")
    assert reverse_string([]) == []
    print("all tests passed")
