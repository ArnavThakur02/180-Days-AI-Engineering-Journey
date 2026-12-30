def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b

num1= int(input("Enter the 1st number:"))
num2 =  int(input("Enter the 2nd number:"))

operation = input("CHOOSE BETWEEN THESE 4 (+,-,*,/):")

if operation =="+":
   print(add(num1,num2))
elif operation =="-":
    print(subtract(num1,num2))
elif operation =="*":
    print(multiply(num1,num2))
elif operation =="/":
    if num2==0:
        print("division by zero invalid")
    else:
        print(divide(num1,num2))
else:
    print("Invalid Operation")