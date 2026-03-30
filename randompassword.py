import random

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"

password = ""

for i in range(2):
    password += random.choice(lower)

for i in range(2):
    password += random.choice(upper)

for i in range(2):
    password += random.choice(numbers)

password = list(password)
random.shuffle(password)
password = "".join(password)

print(password)