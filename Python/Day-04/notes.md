# 📘 DAY 4 – FILE HANDLING AND JSON

**📅 Date:** 31/12/2026

## 1. Opening Files
File handling allows Python to create, read and modify files. `with` closes the file automatically.

| Mode | Meaning |
|---|---|
| `"r"` | Read (file must exist) |
| `"w"` | Write (erases old content) |
| `"a"` | Append (adds at the end) |

## 2. Write and Append

**Write mode:**
```python
with open("diary.txt", "w") as f:
    f.write("Monday\n")
```

**Append mode:**
```python
with open("diary.txt", "a") as f:
    f.write("Tuesday\n")
```

**Remember:**
- `write()` writes content into a file.
- `\n` moves content to a new line.
- `"w"` replaces existing content.
- `"a"` preserves existing content and adds new content.

## 3. Read Files

```python
with open("diary.txt", "r") as f:
    for line in f:
        print(line.strip())
```

**Important methods:**
- `read()`: reads the entire file.
- `readline()`: reads one line.
- `readlines()`: returns all lines as a list.
- `strip()`: removes surrounding whitespace.

## 4. Handling Missing Files
Use `try-except` to handle errors.

```python
try:
    with open("abc.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found")
```

> **Important concept:** Exception handling prevents your program from crashing unexpectedly when a file is missing.

## 5. JSON
JSON stands for JavaScript Object Notation. It is used to store and exchange structured data. Python provides the built-in `json` module.

```python
import json

student = {
    "name": "Asha",
    "marks": [80, 92]
}
```

**Important JSON functions:**
- `json.dump()`: save Python data into a JSON file.
- `json.load()`: read data from a JSON file.
- `json.dumps()`: convert Python data into a JSON string.
- `json.loads()`: convert a JSON string into Python data.

## 6. Important File Handling Concepts
- **File object:** represents an opened file.
- **File path:** location of a file.
- **Append:** adds new content without removing old content.
- **Overwrite:** replaces existing content.
- **Exception handling:** handles file-related errors.
- **JSON persistence:** keeps data saved even after the program closes.
- **`indent=4`:** makes JSON files easier to read.

## 7. PYTHON TASKS

### Task 1: `notes_writer.py`
- Take a line from the user.
- Append it to a file named `diary.txt`.
- Keep previous notes intact.
- Add a newline after every entry.

**Concepts:** `input()`, `open()`, append mode, `write()`, `with`.

### Task 2: `file_stats.py`
- Read a text file.
- Count the total number of lines.
- Count the total number of words.
- Display both counts.

**Concepts:** `read()`, `split()`, `len()`, loops.

### Task 3: `contact_book.py`
- Upgrade your existing contact book.
- Save contacts in a JSON file.
- Load contacts when the program starts.
- Add new contacts.
- Make sure contacts remain saved after closing the program.

**Concepts:** dictionaries, lists, JSON, `json.dump()`, `json.load()`.

### Task 4: `expense_log.py`
- Add expenses to a JSON file.
- Store expense details.
- Read saved expenses.
- Calculate and display the total expenses.

**Concepts:** JSON, dictionaries, lists, loops, addition.

## 8. DSA TASKS

### Task 1: Find the Missing Number
Given a list containing numbers from 1 to n with one missing number, find the missing number.

```text
numbers = [1, 2, 4, 5]
Expected output: 3
```

**Concepts:** lists, loops, arithmetic, sum of natural numbers.

### Task 2: Merge Two Sorted Lists Without `sort()`
Merge two already sorted lists into one sorted list without using `sort()` or `sorted()`.

```text
a = [1, 4]
b = [2, 3]
Expected output: [1, 2, 3, 4]
```

**Concepts:** two pointers, while loops, list indexing, `append()`, comparing elements.

## ✅ DAY 4 PROGRESS TRACKER

### Python
- [ ] `notes_writer.py`
- [ ] `file_stats.py`
- [ ] `contact_book.py`
- [ ] `expense_log.py`

### DSA
- [ ] Find the missing number
- [ ] Merge two sorted lists without `sort()`

---

**DAY 4 RULE:** Understand the concepts, attempt each task yourself, and review mistakes before moving to the next task.
