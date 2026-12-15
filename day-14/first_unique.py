"""Day 14: first non-repeating character in a string.

Count character frequencies first, then scan again in order and
return the first character whose count is exactly one.
Returns None when every character repeats.
"""


def first_unique(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None


if __name__ == "__main__":
    assert first_unique("leetcode") == "l"
    assert first_unique("loveleetcode") == "v"
    assert first_unique("aabb") is None
    assert first_unique("") is None
    assert first_unique("z") == "z"
    print("all tests passed")
