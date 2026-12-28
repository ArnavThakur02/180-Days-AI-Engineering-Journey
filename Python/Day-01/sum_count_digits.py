n = int(input("Enter a number:"))
n = abs(n)
sum=0
count=0
while(n>0):
    digit = n%10
    sum+=digit
    count+=1
    n = n//10
print("sum of digits:",sum)
print("count of digits:",count)