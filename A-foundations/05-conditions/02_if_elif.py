age = int(input("Enter Age: "))

if age >= 18:
    print(f"Age: {age}, NC-17 (No Children 17 and Under Admitted)")
elif age < 18:
    print(f"Age: {age}, Teen content") 
print("Thanks for your attention.")