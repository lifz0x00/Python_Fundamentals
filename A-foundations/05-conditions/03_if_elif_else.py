value = int(input("Enter value (1~100): "))

if value < 0 or value > 100:
    print("Invalid number")
elif value >= 85:
    print(f"Value: {value}")
    print(f"Grade A")
elif value >= 75:
    print(f"Value: {value}")
    print(f"Grade B")
elif value >= 65:
    print(f"Value: {value}")
    print(f"Grade C")
elif value >= 45:
    print(f"Value: {value}")
    print(f"Grade D")
else:
    print(f"Value: {value}")
    print(f"Grade E")