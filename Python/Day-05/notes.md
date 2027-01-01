# 📘 DAY 5 – EXCEPTION HANDLING

**📅 Date:** 01/01/2027  
**Topic:** Python Exception Handling

## 1. What is an Exception?

An exception is an error that occurs while a program is running.

If an exception is not handled, the program may stop unexpectedly.

**Example:**
```python
number = int("abc")
```
Output: `ValueError`

Python cannot convert `"abc"` into an integer.

## 2. Common Types of Exceptions

| Exception | Meaning | Example |
|---|---|---|
| `ValueError` | Correct type, invalid value | `int("abc")` |
| `TypeError` | Incorrect data type operation | `"5" + 5` |
| `ZeroDivisionError` | Division by zero | `10 / 0` |
| `IndexError` | List index doesn't exist | `[10, 20][5]` |
| `KeyError` | Dictionary key doesn't exist | `{"a": 1}["b"]` |
| `FileNotFoundError` | File doesn't exist | Opening a missing file |
| `NameError` | Variable is not defined | `print(total)` |
| `AttributeError` | Attribute or method doesn't exist | `(10).append(5)` |

## 3. try and except

Used to handle exceptions without unexpectedly stopping the program.

**Syntax:**
```python
try:
    # Risky code
except ErrorType:
    # Error handling code
```

**Example:**
```python
try:
    age = int(input("Enter age: "))
    print("Age:", age)

except ValueError:
    print("Please enter a valid number.")
```

**Remember:**
- `try` contains code that might cause an exception.
- `except` handles the specified exception.
- The `except` block runs only when a matching exception occurs.

## 4. Handling Multiple Exceptions

A program can have multiple `except` blocks.

```python
try:
    number = int(input("Enter number: "))
    result = 100 / number

except ValueError:
    print("Enter numbers only.")

except ZeroDivisionError:
    print("Cannot divide by zero.")
```

**Important:** Python executes the first matching `except` block.

## 5. else Block

The `else` block executes only when no exception occurs inside `try`.

```python
try:
    number = int(input("Enter number: "))

except ValueError:
    print("Invalid input.")

else:
    print("Valid number:", number)
```

**Remember:** `else` is optional.

## 6. finally Block

The `finally` block always executes, whether an exception occurs or not.

```python
try:
    number = 10 / 2

except ZeroDivisionError:
    print("Division error.")

finally:
    print("Program finished.")
```

**Uses:**
- Closing files.
- Releasing resources.
- Cleaning up operations.

## 7. Using as e (Error Message)

`as e` stores the exception object in a variable so we can access its error message.

```python
try:
    number = int("hello")

except ValueError as e:
    print("Error:", e)
```

**Remember:** `e` is just a variable name. You can use another name too.

## 8. raise Keyword

The `raise` keyword is used to manually generate an exception.

**Example:**
```python
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")

    return age
```

**Uses:**
- Validating user input.
- Preventing invalid transactions.
- Enforcing business rules.

## 9. Custom Exceptions

We can create our own exception classes by inheriting from `Exception`.

```python
class InsufficientBalanceError(Exception):
    pass
```

This is useful when built-in exceptions do not clearly describe a particular application error.

## 10. Important Difference

| Keyword | Purpose |
|---|---|
| `try` | Tests risky code |
| `except` | Handles exceptions |
| `else` | Runs if no exception occurs |
| `finally` | Always executes |
| `raise` | Generates an exception |

## 11. Best Practices

1. Handle specific exceptions instead of using a general `except`.
2. Keep the `try` block as small as possible.
3. Don't hide errors using an empty `except`.
4. Use meaningful error messages.
5. Use `raise` when invalid conditions must be rejected.
6. Don't use exceptions as a replacement for normal program logic.

---

# 📝 DAY 5 – PRACTICE TASKS

## Python Tasks

**Task 1 – safe_input.py**
- Keep asking the user for a number.
- Handle invalid input using `ValueError`.
- Stop asking when valid input is entered.

**Task 2 – safe_divide.py**
- Take two numbers from the user.
- Perform division.
- Handle invalid input and division by zero.

**Task 3 – list_access.py**
- Create a list of numbers.
- Ask the user for an index.
- Display the corresponding element.
- Handle invalid input and `IndexError`.

**Task 4 – bank.py**
- Create deposit and withdrawal functionality.
- Reject negative or zero transaction amounts.
- Raise `ValueError` for invalid amounts.
- Raise an appropriate exception if the withdrawal exceeds the balance.
- Display the updated balance after a successful transaction.

## DSA Tasks

**Task 1 – Find First Repeated Number**

Input:
```python
numbers = [5, 3, 4, 3, 5]
```
Expected output:
```text
3
```

Hint: Use a set to track visited numbers.

**Task 2 – Check Anagrams**

Input:
```python
word1 = "listen"
word2 = "silent"
```
Expected output:
```text
True
```

Hint: Compare character frequencies or sorted characters.

---

## 🎯 Day 5 Learning Checklist

- [ ] Understand exceptions.
- [ ] Identify common exception types.
- [ ] Use try and except.
- [ ] Handle multiple exceptions.
- [ ] Understand else and finally.
- [ ] Use `as e`.
- [ ] Understand the raise keyword.
- [ ] Understand custom exceptions.
- [ ] Complete all 4 Python tasks.
- [ ] Complete both DSA tasks.

**Today's learning goal:** Write Python programs that handle errors properly instead of crashing unexpectedly.

**Remember: Understand the concept → Practise → Debug → Complete.**
