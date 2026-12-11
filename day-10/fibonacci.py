"""Day 10 — Fibonacci numbers with memoization.

The Fibonacci sequence adds the two previous numbers to get the next
one: 0, 1, 1, 2, 3, 5, 8, ... A plain recursive version recomputes
the same values over and over. Memoization stores each result the
first time it is computed, so every number is worked out only once.
"""

from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def fib_sequence(count):
    return [fib(i) for i in range(count)]


def main() -> None:
    print(fib_sequence(10))


if __name__ == "__main__":
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(6) == 8
    assert fib(10) == 55
    assert fib(50) == 12586269025
    assert fib_sequence(7) == [0, 1, 1, 2, 3, 5, 8]
    assert fib_sequence(0) == []
    main()
