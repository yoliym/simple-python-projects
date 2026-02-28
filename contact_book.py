contacts = []  # list to store contact dictionaries

while True:
    print("\n^^^^^^^^^^^^^^^^^^^^^^^^")
    print("     CONTACT BOOK       ")
    print("^^^^^^^^^^^^^^^^^^^^^^^^")
    print("1. Add a contact")
    print("2. View all contacts")
    print("3. Search for a contact")
    print("4. Update a contact")
    print("5. Delete a contact")
    print("6. Exit the program")

    try:
        choice = int(input("What are you looking for (1–6): "))
    except ValueError:
        print("Please enter a number from 1–6.")
        continue

    if choice == 1:
        name = input("Name: ")
        phone_number = input("Phone number: ")
        contacts.append({"name": name, "phone": phone_number})
        print(f"{name} added successfully!")

    elif choice == 2:
        if not contacts:
            print("No contacts yet.")
        else:
            for c in contacts:
                print(f"Name: {c['name']}, Phone: {c['phone']}")

    elif choice == 3:
        search_name = input("Enter name to search: ")
        found = False
        for c in contacts:
            if c["name"].lower() == search_name.lower():
                print(f"Found — Name: {c['name']}, Phone: {c['phone']}")
                found = True
        if not found:
            print("Contact not found.")

    elif choice == 4:
        name_to_update = input("Enter name to update: ")
        for c in contacts:
            if c["name"].lower() == name_to_update.lower():
                new_phone = input("Enter new phone number: ")
                c["phone"] = new_phone
                print("Contact updated successfully!")
                break
        else:
            print("Contact not found.")

    elif choice == 5:
        name_to_delete = input("Enter name to delete: ")
        for c in contacts:
            if c["name"].lower() == name_to_delete.lower():
                contacts.remove(c)
                print("Contact deleted successfully!")
                break
        else:
            print("Contact not found.")

    elif choice == 6:
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number from 1–6.")