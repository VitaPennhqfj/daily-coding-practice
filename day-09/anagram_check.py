"""Day 9 — Anagram check with character counts.

Two words are anagrams when they use exactly the same letters the
same number of times. Count the letters of each word with a
dictionary and compare the counts.
"""


def letter_counts(word):
    counts = {}
    for ch in word.lower():
        if ch.isalpha():
            counts[ch] = counts.get(ch, 0) + 1
    return counts


def is_anagram(first, second):
    return letter_counts(first) == letter_counts(second)


def main() -> None:
    print(is_anagram("listen", "silent"))


if __name__ == "__main__":
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert is_anagram("aab", "aba")
    assert not is_anagram("hello", "world")
    assert not is_anagram("abc", "ab")
    assert is_anagram("", "")
    main()
