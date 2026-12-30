# 📘 Day 3: Python Functions and Modules

**📅 Date:** 30/12/2026

## 1. Functions
A function is a reusable block of code that performs a particular task.

```python
def greet():
    print("Hello")

greet()
```

## 2. Parameters and Arguments
**Parameters** receive values inside a function. **Arguments** are the values passed when calling it.

```python
def add(a, b):
    print(a + b)

add(10, 20)
```

## 3. Return Statement
`return` sends a result back from a function.

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

## 4. Functions with Conditions

```python
def check(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check(10))
```

## 5. Functions with Loops

```python
def total(n):
    total_sum = 0
    for i in range(1, n + 1):
        total_sum += i
    return total_sum

print(total(5))    # Output: 15
```

## 6. Modules
A module is a Python file containing reusable functions, variables or classes.

```python
# Import complete module
import math
print(math.sqrt(25))

# Import a specific function
from math import sqrt
print(sqrt(25))

# Import with an alias
import math as m
print(m.factorial(5))
```

## 7. Built-in Modules

| Module | Use |
|---|---|
| `math` | Mathematical operations |
| `random` | Random numbers |
| `datetime` | Date and time |
| `os` | Operating system operations |
| `statistics` | Statistical calculations |

## 8. Important Concepts

| Concept | Remember |
|---|---|
| Division by zero | Check the divisor first |
| Factorial | 5! = 5 × 4 × 3 × 2 × 1 = 120 |
| Palindrome | Reads the same backwards, e.g. `madam` |
| Celsius to Fahrenheit | F = (C × 9/5) + 32 |
| Fahrenheit to Celsius | C = (F − 32) × 5/9 |
| Sorted list | Compare each item with the next |
| Move zeros | Keep the order of other items |

---

## ✅ Day 3 Tasks

### Python

- [ ] `calculator.py`: functions for +, -, *, / and handle division by zero
- [ ] `factorial.py`: return factorial using a loop
- [ ] `palindrome.py`: return `True` if a word reads the same backwards
- [ ] `converter.py`: Celsius and Fahrenheit conversion functions
- [ ] `main.py`: import `converter` and use it

### DSA

- [ ] Check whether a list is sorted in ascending order
- [ ] Move all zeros to the end: `[0, 1, 0, 3, 12]` → `[1, 3, 12, 0, 0]`
