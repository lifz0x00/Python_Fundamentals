# list
print("list\n---")
messages = ["morning", "afternoon", "evening"]
for m in messages:
    print(m)

# tuple
print("\ntuple\n---")
numbers_tuple = ("twenty four", 24)
for n in numbers_tuple:
    print(n)

# string
print("\nstring\n---")
for char in "hello python":
    print(char)

# dict
print("\ndictionary\n---")
bio = {
    "name": "toyota cammary",
    "year": 1993
}

for key in bio:
    print(f"key: {key}, value: {bio[key]}")

# dict
print("\nset\n---")
numbers_set = {"twenty four", 24}

for n in numbers_set:
    print(n)