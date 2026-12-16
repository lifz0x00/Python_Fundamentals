username = "lifz0x00"
password = "P@ssw0rd"
first_name, last_name = "Mochammad Alif", "Kurniawan"
age = 26
gpa = 3.65
male:bool = True
point1, point2, point3, point4 = 10, 20, 30, 50
avg_point = (point1 + point2 + point3 + point4) / 4

print(f"username: {username}")
print(f"password: {password}")
print(f"first_name: %s, last_name: %s" % (first_name, last_name))
print(f"age: {age}")
print(f"gpa: {gpa}")
print(f"male: {male}")
print(f"avg point: {avg_point:.2f}")