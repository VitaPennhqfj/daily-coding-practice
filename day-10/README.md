# Day 10 — Fibonacci（斐波那契数列）

斐波那契数列的每一项是前两项之和：0、1、1、2、3、5、8……直接递归会把同一个值反复算很多遍；用 `functools.lru_cache` 做记忆化，每个值只算一次，`fib(50)` 也能立刻出结果。

运行：

```bash
python3 day-10/fibonacci.py
```
