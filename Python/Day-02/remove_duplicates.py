numbers =[4,2,4,1,2,5]
updated_numbers = []
for i in range(len(numbers)):
    if numbers[i] not in updated_numbers:
        updated_numbers.append(numbers[i])

print(updated_numbers)
