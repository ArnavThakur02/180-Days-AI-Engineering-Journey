def celsius(n):
    return(n*9/5)+32
def fahrenheit(n):
    return((n-32)*5/9)

cels = int(input("Enter temperature in celsius:"))
fah =  int(input("Enter temperature in fahrenheit:"))

a=celsius(cels)
b=fahrenheit(fah)

print("temperature in degree F from degree C:",a)
print("temperature in degree C from degree f:",b)
