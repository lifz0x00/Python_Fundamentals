# variable declaration
bool_1 = True
bool_0 = False

# data
print(f"bool_1: {bool_1}, bool_0: {bool_0}\n")

# calculation
logical_and = bool_1 and bool_0
logical_or = bool_1 or bool_0
logical_not = not bool_1

# print
print("AND\n---")
print(f"{bool_1} AND {bool_0} = {logical_and}")
print("\nOR\n---")
print(f"{bool_1} OR {bool_0} = {logical_or}")
print("\nNOT\n---")
print(f"not{bool_1} = {logical_not}")