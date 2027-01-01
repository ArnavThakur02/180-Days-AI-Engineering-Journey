lines = 0
words = 0

try:
    with open("sample.txt", "r") as f:
        for line in f:
            lines += 1
            words += len(line.split())

    print("Lines:", lines)
    print("Words:", words)

except FileNotFoundError:
    print("File not found")