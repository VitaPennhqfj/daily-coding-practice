# Day 5 — Binary search（二分查找）

在已排好序的列表里找一个数，找到返回下标，找不到返回 -1。

做法：每次取中间元素比较，目标更大就去右半边找，更小就去左半边找，搜索范围每次减半。

运行：

```bash
python3 day-05/binary_search.py
```
