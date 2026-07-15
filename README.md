# Valid Parentheses

Solution for the Blind 75 **Valid Parentheses** problem.

## Problem

Given a string containing only the characters `(`, `)`, `{`, `}`, `[` and `]`, determine if the input string is valid.

A string is valid if:

- Every opening bracket has a corresponding closing bracket.
- Brackets close in the correct order.

### Example

Input:

```text
()[]{}
```

Output:

```text
True
```

---

## Approach

This solution uses a **stack**.

- Push every opening bracket onto the stack.
- When a closing bracket appears, check whether it matches the top of the stack.
- If it matches, remove the opening bracket.
- Otherwise, the string is invalid.
- At the end, the stack must be empty.

---

## Complexity Analysis

**Time Complexity:** `O(n)`

**Space Complexity:** `O(n)`

---

## Files

```text
solution.py       -> Stack implementation
test_solution.py  -> Test cases
README.md         -> Problem explanation
```

---

## How to Run

Run the solution:

```
python3 solution.py
```

Run the tests:

```
python3 test_solution.py
```

---

## Status

✅ Completed
