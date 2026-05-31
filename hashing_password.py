import hashlib

password = input("Enter password: ")

hashed_password = hashlib.sha256(password.encode()).hexdigest()

print("Original password:", password)
print("Hashed password:", hashed_password)


# simple hashing project

username = input("Username: ")
password = input("Password: ")

hashed_input = hashlib.sha256(password.encode()).hexdigest()

with open("users.txt", "r") as file:
    users = file.readlines()

found = False

for user in users:
    stored_user, stored_hash = user.strip().split(",")

    if username == stored_user and hashed_input == stored_hash:
        print("Login successful ")
        found = True
        break

if not found:
    print("Invalid credentials ")