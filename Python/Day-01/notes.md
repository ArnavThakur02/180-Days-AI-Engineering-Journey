# DAY 1 – PYTHON VARIABLES, CONDITIONS AND LOOPS

**Date:** 28/12/2026

## 1. VARIABLES AND INPUT
A variable stores a value. `input()` returns text, so convert it when you need a number.

```python
age = 19                      # int
name = "Asha"                 # str
n = int(input("Number: "))
```

## 2. CONDITIONS
Conditions decide which code runs.

```python
if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")
```

## 3. FOR LOOP
`range()` stops before the last number.

```python
for i in range(1, 4):         # 1, 2, 3
    print(i)
```

## 4. WHILE LOOP
A while loop repeats as long as its condition is true.

```python
total = 0
x = 58
while x > 0:
    total += x % 10           # take last digit
    x //= 10                  # drop last digit
print(total)                  # 13
```

## 5. RANDOM NUMBERS

```python
import random
secret = random.randint(1, 100)    # includes 1 and 100
```

## 6. IMPORTANT CONCEPTS
- `=` assigns a value, `==` compares.
- `/` gives a decimal, `//` rounds down, `%` gives the remainder.
- `and` / `or` combine conditions.
- `break` exits a loop, `continue` skips to the next round.
- Indentation decides what is inside a block.

## 7. DAY 1 TASKS

### PYTHON TASKS
1. even_odd.py – Even or odd, and positive, negative or zero.
2. grade_calculator.py – Grade from marks.
3. multiplication_table.py – Table from 1 to 10.
4. sum_count_digits.py – Sum and count of digits.
5. prime_check.py – Check whether a number is prime.
6. number_guessing_game.py – Guessing game with hints and attempts.

### DSA TASKS
1. largest_second_largest.py – Find the largest and second largest without sorting or `max()`.
