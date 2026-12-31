"""Day 26: happy number."""


def is_happy(n: int) -> bool:
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1


if __name__ == "__main__":
    assert is_happy(19) is True
    assert is_happy(2) is False
    assert is_happy(1) is True
    print("all tests passed")
