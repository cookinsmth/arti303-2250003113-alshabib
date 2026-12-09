# AI usage log

**Fatim Mohammed Alshabib · 2250003113 · AI01**

AI assistant used: **Claude (Anthropic)**. It was used to help complete the labs; the AI checkpoint entries below record each lab's exact prompt, what the assistant produced, and what checking it showed.

## Lab 01 – Environment & Python Basics

- **Date:** 2026-12-09
- **Pattern:** Generate and verify
- **Prompt (exact):** "Write a Python program that stores a person's name and age as variables and prints a sentence combining them."
- **What it produced:** A three-line program: `name = "Alice"`, `age = 30`, and an f-string `print`. It ran and printed "Alice is 30 years old."
- **What I checked / found:** It is correct and readable. It hard-codes the values (no `input()`), and `age` is an `int`, so it would need `str()` without the f-string.
- **Where:** `notebooks/lab01.ipynb`, AI checkpoint section

## Lab 02 – Lists, Tuples, Sets & Dictionaries

- **Date:** 2026-12-09
- **Pattern:** Compare and choose
- **Prompt (exact):** "Write a Python function that removes duplicate values from a list."
- **What it produced:** `list(dict.fromkeys(items))`, which gave `[3, 1, 2]` for `[3, 1, 2, 3, 1]`. The common alternative `list(set(items))` gave `[1, 2, 3]`.
- **What I checked / found:** Both remove duplicates, but `set` loses the original order. I used the order-preserving version because the prompt never said whether order mattered.
- **Where:** `notebooks/lab02.ipynb`, AI checkpoint section
