Day 1 – Python Fundamentals

Date: 28 December 2026

1. Input and Data Types

n = int(input("Enter number: "))
name = input("Enter name: ")
price = float(input("Enter price: "))

- "input()" takes input from the user as text (string).
- "int()" converts a value into an integer.
- "float()" converts a value into a decimal.
- "str()" converts a value into text.

2. Conditional Statements (if, elif, else)

Used for decision-making.

if condition:
    print("True")
elif another_condition:
    print("Another condition")
else:
    print("False")

Example:

n = 10

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

3. Comparison Operators

Operator| Meaning
"=="| Equal to
"!="| Not equal
">"| Greater than
"<"| Less than
">="| Greater than or equal
"<="| Less than or equal

4. Even and Odd (Modulus Operator)

The "%" operator returns the remainder.

n = 10

if n % 2 == 0:
    print("Even")
else:
    print("Odd")

- Even number: remainder is 0.
- Odd number: remainder is not 0.

5. Logical Operators

Used to combine multiple conditions.

Operator| Meaning
"and"| Both conditions must be true
"or"| At least one condition must be true
"not"| Reverses the condition

Example:

age = 20

if age >= 18 and age <= 60:
    print("Eligible")

6. For Loop

Used when the number of repetitions is known.

for i in range(1, 4):
    print(i)

Output:

1
2
3

Understanding range()

Code| Values
"range(5)"| 0, 1, 2, 3, 4
"range(1, 6)"| 1, 2, 3, 4, 5
"range(1, 11)"| 1 to 10
"range(10, 0, -1)"| 10 to 1

Remember: The ending value is excluded.

7. While Loop

Used when repetition depends on a condition.

x = 5

while x > 0:
    print(x)
    x -= 1

Output:

5
4
3
2
1

Important: Update the variable inside the loop to avoid an infinite loop.

8. Break and Continue

break

Immediately exits the loop.

for i in range(1, 10):
    if i == 5:
        break
    print(i)

continue

Skips the current iteration.

for i in range(1, 6):
    if i == 3:
        continue
    print(i)

9. Arithmetic Operators

Operator| Meaning| Example
"+"| Addition| "5 + 2 = 7"
"-"| Subtraction| "5 - 2 = 3"
"*"| Multiplication| "5 * 2 = 10"
"/"| Division| "5 / 2 = 2.5"
"//"| Floor division| "5 // 2 = 2"
"%"| Remainder| "5 % 2 = 1"
"**"| Power| "5 ** 2 = 25"

10. Digit Extraction

Important for digit sum and digit count programs.

x = 58

digit = x % 10
print(digit)  # 8

x = x // 10
print(x)      # 5

Extracting all digits

total = 0
x = 58

while x > 0:
    digit = x % 10
    total += digit
    x //= 10

- "% 10" extracts the last digit.
- "// 10" removes the last digit.
- "total" stores the sum of digits.

11. Counters and Accumulators

Counter

Counts how many times something happens.

count = 0
count += 1

Accumulator

Stores a running total.

total = 0
total += 5
total += 10

print(total)  # 15

12. Prime Numbers

A prime number:

- Is greater than 1.
- Has exactly two factors: 1 and itself.

Examples:

- Prime: 2, 3, 5, 7, 11
- Not prime: 1, 4, 6, 8, 9, 10

Useful condition:

n % i == 0

This checks whether "i" divides "n" exactly.

13. Random Module

Used for number guessing games.

import random

secret = random.randint(1, 100)

- "import random" imports the random module.
- "randint(1, 100)" generates a random integer.
- Both 1 and 100 are included.

14. Lists

A list stores multiple values.

numbers = [12, 35, 1, 10, 34]

Accessing elements

print(numbers[0])   # First element
print(numbers[1])   # Second element
print(numbers[-1])  # Last element

Traversing a list

for num in numbers:
    print(num)

Useful list operations

Operation| Purpose
"len(numbers)"| Counts elements
"numbers[0]"| First element
"numbers[-1]"| Last element
"append(x)"| Adds an element
"remove(x)"| Removes an element

For DSA problems, practise comparing list elements one by one.

15. Important Reminders

- "=" assigns a value.
- "==" compares two values.
- "%" returns the remainder.
- "//" performs floor division.
- "and" / "or" combine conditions.
- "break" exits a loop.
- "continue" skips an iteration.
- "range()" excludes the ending value.
- Python uses indentation to define code blocks.
- A loop must have a proper stopping condition.

---

Day 1 Practice Tasks

Complete these programs independently.

1. Even/odd, plus positive, negative or zero.
2. Grade calculator:
   - 90+ = A
   - 75+ = B
   - 60+ = C
   - 40+ = D
   - Below 40 = F
3. Multiplication table from 1 to 10.
4. Sum and count of digits.
5. Prime check (1 is not prime).
6. Guessing game with hints and attempt count.
7. DSA: Find largest and second largest in "[12, 35, 1, 10, 34]", without sorting or "max()".

Goal: Understand the concepts and write all seven programs without copying ready-made solutions.
