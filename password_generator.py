import random
import string

print("=" * 40)
print("    RANDOM PASSWORD GENERATOR")
print("=" * 40)

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits

password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:", password)