
def move_zeros(numbers):
    result = []

    for i in numbers:
        if i != 0:
            result.append(i)

    zeros = numbers.count(0)

    for i in range(zeros):
        result.append(0)

    return result


a = [0, 1, 0, 3, 12]
print(move_zeros(a))
