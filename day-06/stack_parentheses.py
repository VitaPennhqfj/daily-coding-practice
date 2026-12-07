"""Day 6 — Stack: valid parentheses.

Check whether a string of brackets is balanced and correctly nested.
Push each opening bracket onto a stack; on a closing bracket, the top
of the stack must be its matching opener. Runs in O(n) time.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENERS = set(PAIRS.values())


def is_balanced(text):
    stack = []
    for char in text:
        if char in OPENERS:
            stack.append(char)
        elif char in PAIRS:
            if not stack or stack.pop() != PAIRS[char]:
                return False
    return not stack


def main() -> None:
    for sample in ("()", "()[]{}", "(]", "([)]", "{[]}", ""):
        print(f"{sample!r}: {is_balanced(sample)}")


if __name__ == "__main__":
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("()[]{}") is True
    assert is_balanced("{[]}") is True
    assert is_balanced("(]") is False
    assert is_balanced("([)]") is False
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    main()
