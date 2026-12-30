import converter
a = int(input("Enter degree in celsius:"))
b = int(input("Enter degree in fahrenheit:"))

c = converter.celsius(a)
d = converter.fahrenheit(b)

print("degree C to degree F:",c)
print("degree F to degree C:",d)