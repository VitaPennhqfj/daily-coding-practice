# Day 6: Stack parentheses check

Check whether a bracket string is balanced and correctly nested, using a stack:

- Push each opening bracket (`(`, `[`, `{`) onto the stack.
- On a closing bracket, pop the stack and require it to be the matching opener.
- The string is valid only if the stack is empty at the end.

## Run

```bash
python3 day-06/stack_parentheses.py
```

The script runs its `assert` self-tests first, then prints a few examples.
