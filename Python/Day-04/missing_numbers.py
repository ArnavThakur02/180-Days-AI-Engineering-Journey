numbers=[1,2,3,4,5,7]
expected=((len(numbers)+1)*(len(numbers)+2))//2
actual=0
for num in numbers:
    actual+=num

result=expected-actual
print("Missing Number:",result)