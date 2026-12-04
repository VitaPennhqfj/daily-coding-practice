"""Day 3 — Prime check.

A prime number is a natural number greater than 1 whose only
divisors are 1 and itself.
"""


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def main() -> None:
    for n in range(1, 51):
        print(f"{n}: {is_prime(n)}")


if __name__ == "__main__":
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(25) is False
    assert is_prime(29) is True
    assert is_prime(49) is False
    main()
