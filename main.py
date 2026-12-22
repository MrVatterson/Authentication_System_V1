
import time
import json
import bcrypt
import getpass


class Authentication:
    Users = []

    def __init__(self, username, password):
        self.username = username
        self.password = password
        type(self).Users.append(self)

    @classmethod
    def create_account(cls):
        while True:
            username = input("Enter username: ").strip()

            if len(username) < 8:
                print("Your username must have at least 8 characters")
                continue

            for user in cls.Users:
                if username == user.username:
                    print("Username is already taken")
                    break
            else:
                break

        while True:
            password = getpass.getpass("Enter password: ")
            confirm_password = getpass.getpass("Confirm password: ")

            if password != confirm_password:
                print("Passwords do not match")

            elif len(password) < 6:
                print("Your password is weak")

            elif len(password.encode()) > 72:
                print("Your password is too long")

            else:
                break

        hashed_password = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        ).decode()

        user = cls(username, hashed_password)

        cls.save_users()
        print("Account created successfully")

        return user

    @classmethod
    def login(cls):
        count = 0

        while count < 3:
            username = input("Enter username: ").strip()
            password = getpass.getpass("Enter password: ")

            for user in cls.Users:
                if (username == user.username
                    and len(password.encode()) <= 72
                    and bcrypt.checkpw(
                        password.encode(),
                        user.password.encode()
                    )):

                    print("Logging in...")
                    time.sleep(1)
                    print("Login successful")
                    print(f"Welcome back {username}")
                    return

            print("Invalid username or password")
            count += 1
            print(f"Attempts remaining: {3 - count}")

        print("Maximum attempts reached")
        print("Try again later")

    @classmethod
    def exit(cls):
        print("Thank you for using our services")

    @classmethod
    def save_users(cls):
        data = []

        for user in cls.Users:
            data.append(vars(user))

        with open("users.json", "w") as file:
            json.dump(data, file, indent=4)

    @classmethod
    def load_users(cls):
        try:
            with open("users.json", "r") as file:
                data = json.load(file)

            cls.Users = []

            for user_data in data:
                cls(
                    user_data["username"],
                    user_data["password"]
                )

        except FileNotFoundError:
            cls.Users = []

    @classmethod
    def delete_account(cls):
        count = 0

        while count < 3:
            username = input("Enter username: ").strip()
            password = getpass.getpass("Enter password: ")

            for user in cls.Users:
                if (username == user.username
                    and len(password.encode()) <= 72
                    and bcrypt.checkpw(
                        password.encode(),
                        user.password.encode()
                    )):

                    while True:
                        confirm = input(
                            "Are you sure you want to delete "
                            "your account? (yes/no): "
                        ).strip().lower()

                        if confirm == "yes":
                            cls.Users.remove(user)
                            cls.save_users()
                            print("Account deleted successfully")
                            return

                        elif confirm == "no":
                            print("Operation cancelled")
                            return

                        else:
                            print("Please enter yes or no")

            print("Invalid username or password")
            count += 1
            print(f"Attempts remaining: {3 - count}")

        print("Maximum attempts reached")
        print("Try again later")

    @classmethod
    def change_password(cls):
        count = 0

        while count < 3:
            username = input("Enter your username: ").strip()
            password = getpass.getpass("Enter current password: ")

            for user in cls.Users:
                if (username == user.username
                    and len(password.encode()) <= 72
                    and bcrypt.checkpw(
                        password.encode(),
                        user.password.encode()
                    )):

                    while True:
                        new_password = getpass.getpass(
                            "Enter new password: "
                        )

                        confirm_password = getpass.getpass(
                            "Confirm new password: "
                        )

                        if new_password != confirm_password:
                            print("Passwords do not match")

                        elif len(new_password) < 6:
                            print("Your password is weak")

                        elif len(new_password.encode()) > 72:
                            print("Your password is too long")

                        else:
                            break

                    hashed_password = bcrypt.hashpw(
                        new_password.encode(),
                        bcrypt.gensalt()
                    ).decode()

                    user.password = hashed_password
                    cls.save_users()

                    print("Password changed successfully")
                    return

            print("Credentials are incorrect")
            count += 1
            print(f"Attempts remaining: {3 - count}")

        print("Maximum attempts reached")
        print("Try again later")


def main():
    try:
        Authentication.load_users()

    except (ValueError, KeyError, TypeError, OSError) as e:
        print("Unable to load user accounts:", e)
        return

    while True:
        print("\n==================================")
        print("     AUTHENTICATION SYSTEM V1")
        print("==================================")

        print("1. Create Account")
        print("2. Login")
        print("3. Change Password")
        print("4. Delete Account")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("Enter an integer number")
            continue

        try:
            if choice == 1:
                Authentication.create_account()

            elif choice == 2:
                Authentication.login()

            elif choice == 3:
                Authentication.change_password()

            elif choice == 4:
                Authentication.delete_account()

            elif choice == 5:
                Authentication.exit()
                break

            else:
                print("Invalid choice")

        except Exception as e:
            print("Something went wrong:", e)


if __name__ == "__main__":
    main()
