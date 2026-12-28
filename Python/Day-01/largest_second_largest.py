numbers = [12, 35, 1, 10, 34]

largest = float('-inf')
secondlargest = float('-inf')

for num in numbers:
    if num > largest:
        secondlargest = largest
        largest = num
    elif num > secondlargest and num != largest:
        secondlargest = num

print("LARGEST NO.:", largest)
print("SECOND LARGEST NO.:", secondlargest)
