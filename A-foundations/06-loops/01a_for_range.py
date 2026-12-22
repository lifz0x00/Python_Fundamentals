'''
    range(n)
    range(start, stop)
    range(start, stop, step)
Notes: stop - 1
'''
print("range(n)\n---")
for i in range(5):
    print(f"index: {i}")

print("\nlist()\n---")
my_range = range(5)
print("r: ", list(my_range))

print("\nrange(start ,stop)\n---")
for i in range(0, 3):
    print(f"index: {i}")

print("\nrange(start, stop, step)\n---")
for i in range(2, 10, 2):
    print(f"index: {i}")

# Execution Flow
'''
    1) range()
    2) for-in
    3) print()
'''
