# Password Generator
# CodSoft Python Internship - Task 3

import random
import string


def generate_password(length):
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


while True:

    print("\n" + "=" * 45)
    print("         PASSWORD GENERATOR")
    print("=" * 45)

    print("1. Easy Password (8 Characters)")
    print("2. Medium Password (12 Characters)")
    print("3. Strong Password (16 Characters)")
    print("4. Custom Length")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        length = 8

    elif choice == "2":
        length = 12

    elif choice == "3":
        length = 16

    elif choice == "4":

        try:
            length = int(input("Enter password length: "))

            if length < 4:
                print("Password should be at least 4 characters long.")
                continue

        except ValueError:
            print("Please enter a valid number.")
            continue

    elif choice == "5":
        print("\nThank you for using Password Generator!")
        break

    else:
        print("Invalid choice.")
        continue

    password = generate_password(length)

    print("\nGenerated Password:")
    print(password)