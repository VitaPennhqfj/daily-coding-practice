"""Day 21: valid palindrome (letters/digits, case-insensitive)."""


def is_valid_palindrome(s: str) -> bool:
    chars = [c.lower() for c in s if c.isalnum()]
    return chars == chars[::-1]


if __name__ == "__main__":
    assert is_valid_palindrome("A man, a plan, a canal: Panama") is True
    assert is_valid_palindrome("race a car") is False
    assert is_valid_palindrome(" ") is True
    print("all tests passed")
