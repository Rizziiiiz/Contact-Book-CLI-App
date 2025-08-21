import json
import os


def load_contacts():
    if os.path.exists("contacts.json"):
        with open("contacts.json", "r") as f:
            return json.load(f)
    return {}


def save_contacts(contacts):
    with open("contacts.json", "w") as f:
        json.dump(contacts, f, indent=4)


def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone: ").strip()
    email = input("Enter email: ").strip()
    contacts[name] = {"phone": phone, "email": email}
    print(f" Contact '{name}' added.")


def display_contacts(contacts):
    if not contacts:
        print("No contacts available.")
    else:
        for name, details in contacts.items():
            print(f"{name} -> Phone: {details['phone']}, Email: {details['email']}")


def search_contact(contacts):
    name = input("Enter name to search: ").strip()
    if name in contacts:
        print(f"Found: {name} -> {contacts[name]}")
    else:
        print(" Contact not found.")


def modify_contact(contacts):
    name = input("Enter name to modify: ").strip()
    if name in contacts:
        phone = input("Enter new phone (leave blank to skip): ").strip()
        email = input("Enter new email (leave blank to skip): ").strip()
        if phone:
            contacts[name]["phone"] = phone
        if email:
            contacts[name]["email"] = email
        print(f"Contact '{name}' updated.")
    else:
        print(" Contact not found.")


def delete_contact(contacts):
    name = input("Enter name to delete: ").strip()
    if name in contacts:
        contacts.pop(name)
        print(f" Contact '{name}' deleted.")
    else:
        print(" Contact not found.")


def main():
    contacts = load_contacts()
    while True:
        print("\n Contact Book Menu")
        print("1. Display all contacts")
        print("2. Add contact")
        print("3. Search contact")
        print("4. Modify contact")
        print("5. Delete contact")
        print("6. Save & Exit")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            display_contacts(contacts)
        elif choice == "2":
            add_contact(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            modify_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            save_contacts(contacts)
            print("Contacts saved. ")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
