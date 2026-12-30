
def is_sorted(numbers):
    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i + 1]:
            return False

    return True


a = [10, 60, 30, 40]

if is_sorted(a):
    print("IT IS SORTED")
else:
    print("NOT SORTED")
