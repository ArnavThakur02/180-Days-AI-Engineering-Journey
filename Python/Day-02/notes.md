# DAY 2 – Python Lists, Tuples, Sets and Dictionaries
DATE :- 29/12/2026

## 1. LISTS

A list stores multiple values in a single variable.

- Ordered: Maintains insertion order.
- Mutable: Elements can be changed.
- Allows duplicate values.
- Uses square brackets `[]`.

```python
nums = [3, 1, 3, 5, 2]

print(nums)
print(nums[0])       # First element
print(nums[-1])      # Last element

nums.append(10)      # Add at end
nums.insert(1, 20)   # Add at index 1
nums.remove(3)       # Remove first occurrence
nums.pop()           # Remove last element

print(len(nums))     # Number of elements
print(nums)
```

### Important list methods

| Method | Purpose |
|---|---|
| append(x) | Add element at end |
| insert(i, x) | Insert at index |
| remove(x) | Remove first matching value |
| pop() | Remove last element |
| sort() | Sort the list |
| count(x) | Count occurrences |
| index(x) | Find first index |
| len(list) | Find length |

### List traversal

```python
nums = [10, 20, 30, 40]

for i in nums:
    print(i)
```

Using index:

```python
for i in range(len(nums)):
    print(nums[i])
```

## 2. TUPLES

A tuple stores multiple values but cannot be modified after creation.

- Ordered.
- Immutable.
- Allows duplicates.
- Uses parentheses `()`.

```python
point = (2, 4, 6, 4)

print(point[0])
print(point[-1])
print(len(point))
print(point.count(4))
print(point.index(6))
```

**Important:** You cannot use append(), remove() or change an existing tuple element.

Single-element tuple:

```python
x = (10,)
```

The comma is necessary.

## 3. SETS

A set stores unique elements.

- Unordered.
- Mutable.
- Does not allow duplicates.
- Uses curly brackets `{}`.

```python
nums = [3, 1, 3, 5, 2]

unique = set(nums)

print(unique)
```

Output:
```text
{1, 2, 3, 5}
```

### Important set methods

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a.add(10)          # Add element
a.remove(2)        # Remove element
a.discard(20)      # No error if missing

print(a | b)       # Union
print(a & b)       # Intersection
print(a - b)       # Difference
print(a ^ b)       # Symmetric difference
```

### Set operations

| Operation | Meaning |
|---|---|
| Union `|` | All unique elements |
| Intersection `&` | Common elements |
| Difference `-` | Elements in first set only |
| Symmetric difference `^` | Elements not common |

## 4. DICTIONARIES

A dictionary stores data in key-value pairs.

- Mutable.
- Keys must be unique.
- Values can be duplicated.
- Maintains insertion order.
- Uses curly brackets `{}`.

```python
marks = {
    "Asha": 82,
    "Ravi": 74,
    "Neha": 90
}

print(marks["Asha"])

marks["Ravi"] = 85       # Update value
marks["Arjun"] = 78      # Add new key-value pair

print(marks.get("Neha", 0))
print(marks)
```

### Important dictionary methods

```python
marks = {"Asha": 82, "Ravi": 74}

print(marks.keys())      # All keys
print(marks.values())    # All values
print(marks.items())     # Key-value pairs

marks.update({"Neha": 90})
marks.pop("Ravi")

print(marks)
```

### Dictionary traversal

```python
for name, score in marks.items():
    print(name, score)
```

### Handling missing keys

```python
print(marks.get("Rahul", 0))
```

Returns 0 if Rahul does not exist.

---

## 5. IMPORTANT CONCEPTS FOR TODAY'S TASKS

### A. Sum and average without sum()

```python
nums = [10, 20, 30, 40]

total = 0

for n in nums:
    total += n

average = total / len(nums)

print("Sum:", total)
print("Average:", average)
```

### B. Remove duplicates while keeping original order

```python
nums = [3, 1, 3, 2, 1, 5]

result = []

for n in nums:
    if n not in result:
        result.append(n)

print(result)
```

Output:
```text
[3, 1, 2, 5]
```

### C. Count word frequency

```python
sentence = "apple mango apple banana mango apple"

words = sentence.split()
freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

print(freq)
```

Output:
```text
{'apple': 3, 'mango': 2, 'banana': 1}
```

### D. Find common items using sets

```python
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

common = set(a) & set(b)

print(common)
```

Output:
```text
{3, 4}
```

### E. Contact book using dictionary

```python
contacts = {}

# Add contact
contacts["Rahul"] = "9876543210"

# Search contact
name = "Rahul"

if name in contacts:
    print(contacts[name])
else:
    print("Contact not found")

# Delete contact
contacts.pop("Rahul", None)

print(contacts)
```

---

## 6. DSA PRACTICE

### A. Reverse a list in place

Without reverse() or slicing.

```python
nums = [1, 2, 3, 4, 5]

left = 0
right = len(nums) - 1

while left < right:
    nums[left], nums[right] = nums[right], nums[left]

    left += 1
    right -= 1

print(nums)
```

Output:
```text
[5, 4, 3, 2, 1]
```

Concept: Two Pointers.

### B. Two Sum

Find the positions of two numbers whose sum equals the target.

Input:
```python
nums = [2, 7, 11, 15]
target = 9
```

Expected output:
```text
[0, 1]
```

Approach: Use a dictionary to store previously visited numbers and their indices.

```python
nums = [2, 7, 11, 15]
target = 9

seen = {}

for i in range(len(nums)):
    complement = target - nums[i]

    if complement in seen:
        print([seen[complement], i])
        break

    seen[nums[i]] = i
```

Concepts:
- Dictionary lookup
- Hashing
- Array traversal
- Time complexity: O(n)

---

## 7. TODAY'S CHECKLIST

### Python practice
- [ ] Understand and run all four data structures.
- [ ] Practice list methods.
- [ ] Understand tuple immutability.
- [ ] Practice set operations.
- [ ] Practice dictionary methods.
- [ ] Complete all five programming tasks.

### DSA
- [ ] Reverse list using two pointers.
- [ ] Solve Two Sum using a dictionary.
- [ ] Understand the logic instead of memorising code.

**Goal:** Understand when to use a List, Tuple, Set or Dictionary and apply them to real programming problems.
