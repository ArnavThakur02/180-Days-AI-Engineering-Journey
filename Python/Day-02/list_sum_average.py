numbers = [10, 20, 30, 40]

if len(numbers) == 0:
    print("The list is empty")
else:
    total = 0
    for num in numbers:
        total += num

    average = total / len(numbers)

    print("SUM:", total)
    print("AVERAGE:", average)