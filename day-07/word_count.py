"""Day 7 — Dictionary word count.

Count how many times each word appears in a sentence.
Normalize to lowercase and strip punctuation so "Cat," and "cat"
count as the same word.
"""

import string


def word_count(text):
    counts = {}
    for raw in text.lower().split():
        word = raw.strip(string.punctuation)
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def main() -> None:
    sample = "the cat sat on the mat, and the cat slept"
    print(word_count(sample))


if __name__ == "__main__":
    assert word_count("") == {}
    assert word_count("hello") == {"hello": 1}
    assert word_count("a a b") == {"a": 2, "b": 1}
    assert word_count("Cat, cat CAT") == {"cat": 3}
    assert word_count("the cat sat on the mat, and the cat slept") == {
        "the": 3,
        "cat": 2,
        "sat": 1,
        "on": 1,
        "mat": 1,
        "and": 1,
        "slept": 1,
    }
    main()
