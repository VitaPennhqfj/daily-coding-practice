"""Day 2 — Palindrome check.

A string is a palindrome if it reads the same forwards and backwards,
ignoring case and non-alphanumeric characters (e.g. "A man, a plan,
a canal: Panama").
"""


def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    for sample in ["racecar", "hello", "A man, a plan, a canal: Panama", "No 'x' in Nixon"]:
        print(f"{sample!r}: {is_palindrome(sample)}")


if __name__ == "__main__":
    assert is_palindrome("racecar") is True
    assert is_palindrome("RaceCar") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    assert is_palindrome("ab") is False
    main()
