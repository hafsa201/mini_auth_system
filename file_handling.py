# writing to files "w" rewrites the entire file meaniong the previous data is erased

file = open("test.txt", "w")
file.write("this is a test file")
file.close()

# reading files

file = open("test.txt", "r")
content = file.read()
print(content)
file.close()

# appending (adding ) to files

file = open("test.txt", "a")
file.write("/nNew Line")
file.close()


# basic file saving project 
username = input("Enter your name: ")
password = input("Enter your password: ")

file = open("user_name.txt", "w")

file.write(f"Username: {username}\n")
file.write(f"Password: {password}\n")

file.close()

file = open("user_name.txt", "r")

content = file.read()

print(content)

file.close()

# using oop
class Users:
    def __init__(self,name,password):
        self.name = name
        self.__passwword = password

    def info(self):
        with open("user_name.txt", "a") as file: # using with dosnt require file.close() to be added it automatically closes the file
         file.write(f"Username: {self.name}\n")
         file.write(f"Password: {self.__password}\n")

user1 = Users("hikaru","kiki123")
user1.info()


    

        