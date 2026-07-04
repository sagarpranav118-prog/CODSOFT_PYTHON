# Contact Book
# CodSoft Python Programming Internship - Task 5

contacts = []

while True:

    print("\n" + "=" * 45)
    print("           CONTACT BOOK")
    print("=" * 45)

    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":

        print("\nAdd New Contact")

        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        address = input("Enter Address: ")

        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }

        contacts.append(contact)

        print("\nContact added successfully!")

    elif choice == "2":

        if not contacts:
            print("\nNo contacts available.")

        else:

            print("\nSaved Contacts")
            print("-" * 60)

            for index, contact in enumerate(contacts, start=1):

                print(f"\nContact {index}")

                print(f"Name    : {contact['name']}")
                print(f"Phone   : {contact['phone']}")
                print(f"Email   : {contact['email']}")
                print(f"Address : {contact['address']}")

                print("-" * 60)

    elif choice == "3":

        if not contacts:
            print("\nNo contacts available.")

        else:

            search_name = input("\nEnter contact name to search: ").strip().lower()

            found = False

            for contact in contacts:

                if contact["name"].lower() == search_name:

                    print("\nContact Found")
                    print("-" * 40)

                    print(f"Name    : {contact['name']}")
                    print(f"Phone   : {contact['phone']}")
                    print(f"Email   : {contact['email']}")
                    print(f"Address : {contact['address']}")

                    found = True
                    break

            if not found:
                print("\nContact not found.")

    elif choice == "4":

        if not contacts:
            print("\nNo contacts available.")

        else:

            search_name = input("\nEnter contact name to update: ").strip().lower()

            found = False

            for contact in contacts:

                if contact["name"].lower() == search_name:

                    print("\nEnter New Details")

                    contact["phone"] = input("New Phone Number: ")
                    contact["email"] = input("New Email: ")
                    contact["address"] = input("New Address: ")

                    print("\nContact updated successfully!")

                    found = True
                    break

            if not found:
                print("\nContact not found.")

    elif choice == "5":

        if not contacts:
            print("\nNo contacts available.")

        else:

            search_name = input("\nEnter contact name to delete: ").strip().lower()

            found = False

            for contact in contacts:

                if contact["name"].lower() == search_name:

                    contacts.remove(contact)

                    print("\nContact deleted successfully!")

                    found = True
                    break

            if not found:
                print("\nContact not found.")

    elif choice == "6":
        print("\nThank you for using Contact Book!")
        break

    else:
        print("Invalid choice. Please try again.")