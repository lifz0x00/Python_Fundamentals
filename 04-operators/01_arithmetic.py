# variable declaration
print("Input data\n---")
x = int(input("Enter x: "))
y = int(input("Enter y: "))

# calculation
addition = x + y
subtraction = x - y 
multiplication = x * y
division = x / y
floor_division = x // y
modulo = x % y
exponentiation = x ** y

# print
print("\nData\n---")
print(f"x: {x}, y: {y}")
print("\nCalculation\n---")
print(f"{x} + {y} = {addition}")
print(f"{x} - {y} = {subtraction}")
print(f"{x} * {y} = {multiplication}")
print(f"{x} / {y} = {division}")
print(f"{x} //{y} = {floor_division}")
print(f"{x} % {y} = {modulo}")
print(f"{x} **{y} = {exponentiation}")