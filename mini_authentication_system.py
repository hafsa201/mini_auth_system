import hashlib


class Users:

    # FIXED __init__
    def __init__(self, username, password):
        self.username = username
        self.__password = password

    # ---------------- SIGNUP ----------------
    def signup(self):

        attempts = 0
        locked = "False"

        # hash password
        hashed_password = hashlib.sha256(
            self.__password.encode()
        ).hexdigest()

        # save user into file
        with open("users.txt", "a") as file:

            file.write(
                f"{self.username},{hashed_password},{attempts},{locked}\n"
            )

        print("Account created ✅")

    # ---------------- LOGIN ----------------

    def login(self):

        name = input("Enter your username: ")

        password = input("Enter your password: ")

        # hash entered password
        hashed_input = hashlib.sha256(
            password.encode()
        ).hexdigest()

        # read all users
        with open("users.txt", "r") as file:

            users = file.readlines()

        # updated lines go here
        updated_users = []

        found = False

        # loop through every user
        for user in users:

            # split data
            stored_user, stored_pass, attempts, locked = (
                user.strip().split(",")
            )

            # convert attempts into integer
            attempts = int(attempts)

             # --------------- CHECK USER ----------------

            if name == stored_user:

                # account locked
                if locked == "True":

                    print("Too many wrong attempts. Account locked ❌")

                    updated_users.append(user)

                    found = True

                    break

                # correct password
                if hashed_input == stored_pass:

                    print(f"Login successful ✅ Welcome {name}")

                    attempts = 0
                    locked = "False"

                    found = True
                    break

                # wrong password
                else:

                    print("Wrong password ❌")

                    attempts += 1

                    if attempts >= 3:

                        locked = "True"

                        print("Account locked ❌")

                # rebuild updated line
                new_line = (
                    f"{stored_user},{stored_pass},{attempts},{locked}\n"
                )

                updated_users.append(new_line)

            else:
                # keep unchanged users
                updated_users.append(user)

        # rewrite updated data into file
        with open("users.txt", "w") as file:

            file.writelines(updated_users)

        if not found:
            print("Username not found ❌")



user1 = Users("haf","123")
user1.signup()
user1.login()

            

    

