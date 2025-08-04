# Perfect Number Checker

This Python script checks whether a given number is a **Perfect Number**.

---

## What Is a Perfect Number?

A **Perfect Number** is a positive integer that is equal to the sum of all its **proper divisors** (excluding itself).

**Examples:**
- 6 → 1 + 2 + 3 = 6
- 28 → 1 + 2 + 4 + 7 + 14 = 28
- 12 → 1 + 2 + 3 + 4 + 6 = 16 ≠ 12

---

## How It Works

1. **Find Divisors:**
   - Collect all divisors of the number **less than itself**.
2. **Sum Divisors:**
   - Add up all divisors.
3. **Compare:**
   - If the sum equals the original number, it is **Perfect**.

---

## How to Run

Save the script as `perfect_number_checker.py` and run:

```bash
python perfect_number_checker.py
