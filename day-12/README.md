# Day 12 — Maximum subarray（最大子数组和）

Date: 2026-12-13

在数列里找一段连续元素，使它们的和最大。Kadane 算法只扫一遍：
维护「以当前位置结尾的最优和」——要么把当前值接到前一段后面，
要么从当前值重新开始，取较大者；全程最大值就是答案。

Run:

```bash
python3 day-12/max_subarray.py
```
