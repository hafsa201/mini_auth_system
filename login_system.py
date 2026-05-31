class Users:
    def __init__(self, username, password):
        self.username = username
        self.__password = password

    # SIGN UP (save to file)
    def signup(self):
        with open("users.txt", "a") as file:
            file.write(f"{self.username},{self.__password}\n")

        print("Account created ")

    # LOGIN (check file)
    def login(self):
        name = input("Enter username: ")
        password = input("Enter password: ")

        found = False

        with open("users.txt", "r") as file:
            users = file.readlines()

        for user in users:
            stored_user, stored_pass = user.strip().split(",")

            if name == stored_user and password == stored_pass:
                print(f"Login successful  Welcome {name}")
                found = True
                break

        if not found:
            print("Invalid credentials ")


# ---------------- TEST ----------------

user1 = Users("hikaru", "kiki123")
user1.signup()

user2 = Users("ali", "1234")
user2.signup()

# login test (uses file, not object memory)
test = Users("", "")
test.login()


        
     


        




