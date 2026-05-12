import random
import string

print("PASSWORD GENERATOR")
length = int(input("Enter Passsword Length : "))
character = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(character)

print("Generated Password : ", password)    
