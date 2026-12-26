import random
import string

length = int(input("Enter the length of the password: "))
characters = string.ascii_letters + string.digits + string.punctuation

for number in range(5):
    password = ""
    for i in range(length):
        password += random.choice(characters)
    print(number + 1, "Your password is:", password)