# variable declaration
x = 5
y = 2
print("before swap\n---")
print(f"x: {x}")
print(f"y: {y}")

print("\nafter swap\n---")
x, y = y, x # swap
print(f"x: {x}")
print(f"y: {y}")