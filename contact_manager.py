import json
import os

DATA_FILE = "contacts.json"

class ContactManager:

    def __init__(self):
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, "w") as f:
                json.dump([], f)
        self.load_contacts()

    def load_contacts(self):
        with open(DATA_FILE, "r") as f:
            self.contacts = json.load(f)

    def save_contacts(self):
        with open(DATA_FILE, "w") as f:
            json.dump(self.contacts, f, indent=4)

    def add_contact(self, name, phone, email):
        self.contacts.append({"name": name, "phone": phone, "email": email})
        self.save_contacts()
        print(f"✔ Contact '{name}' added successfully!")

    def view_contacts(self):
        if not self.contacts:
            print("No contacts found.")
            return
        print("\n--- Contact List ---")
        for idx, c in enumerate(self.contacts, 1):
            print(f"{idx}. {c['name']} - {c['phone']} - {c['email']}")

    def search_contact(self, keyword):
        results = [c for c in self.contacts if keyword.lower() in c['name'].lower()]
        if results:
            print("\n--- Search Results ---")
            for c in results:
                print(f"{c['name']} - {c['phone']} - {c['email']}")
        else:
            print("No matching contact found.")

    def delete_contact(self, name):
        initial_len = len(self.contacts)
        self.contacts = [c for c in self.contacts if c['name'].lower() != name.lower()]
        if len(self.contacts) < initial_len:
            self.save_contacts()
            print(f"✔ Contact '{name}' deleted.")
        else:
            print("Contact not found.")

manager = ContactManager()

while True:
    print("\n===== Contact Manager =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        manager.add_contact(name, phone, email)

    elif choice == "2":
        manager.view_contacts()

    elif choice == "3":
        keyword = input("Search name: ")
        manager.search_contact(keyword)

    elif choice == "4":
        name = input("Enter name to delete: ")
        manager.delete_contact(name)

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Try again.")
