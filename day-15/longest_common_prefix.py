"""Day 15: longest common prefix."""


def longest_common_prefix(words: list[str]) -> str:
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


if __name__ == "__main__":
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert longest_common_prefix(["interview", "internet", "internal"]) == "inter"
    assert longest_common_prefix([]) == ""
    assert longest_common_prefix(["alone"]) == "alone"
    print("all tests passed")
