# variable declaration
print("Input data\n---")
x = int(input("Enter x: "))
y = int(input("Enter y: "))

# calculation
equal_to = x == y
not_equal_to = x != y
greater_than = x > y
less_than = x < y
greater_than_or_equal_to = x >= y
less_than_or_equal_to = x <= y

# print
print("\nData\n---")
print(f"x: {x}, y: {y}")
print("\nCalculation\n---")
print(f"{x} == {y} = {equal_to}")
print(f"{x} != {y} = {not_equal_to}")
print(f"{x} > {y} = {greater_than}")
print(f"{x} < {y} = {less_than}")
print(f"{x} >= {y} = {greater_than_or_equal_to}")
print(f"{x} <= {y} = {less_than_or_equal_to}")