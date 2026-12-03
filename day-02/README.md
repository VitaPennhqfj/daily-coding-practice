# Day 2 — Palindrome check（回文判断）

判断一个字符串忽略大小写和非字母数字字符后，正读反读是否相同，
例如 `"A man, a plan, a canal: Panama"` 是回文。

做法：先把字符串清洗为只含小写字母数字的字符，再与反转后的字符串比较。

运行：

```bash
python3 day-02/palindrome.py
```
