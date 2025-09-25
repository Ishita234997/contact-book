import os

CONTACTS_FILE = "contacts.txt"

def load_contacts():
    contacts = []
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            for line in file:
                name, phone, email, address = line.strip().split('|')
                contacts.append({"name": name, "phone": phone, "email": email, "address": address})
    return contacts

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as file:
        for c in contacts:
            line = f"{c['name']}|{c['phone']}|{c['email']}|{c['address']}\n"
            file.write(line)

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    contacts.append({"name": name, "phone": phone, "email": email, "address": address})
    save_contacts(contacts)
    print("✅ Contact added.")

def view_contacts():
    if not contacts:
        print("No contacts to display.")
        return
    for i, c in enumerate(contacts):
        print(f"\n[{i+1}] {c['name']} | 📞 {c['phone']} | ✉️ {c['email']} | 🏠 {c['address']}")

def search_contact():
    keyword = input("Enter name or phone to search: ").lower()
    found = [c for c in contacts if keyword in c["name"].lower() or keyword in c["phone"]]
    if not found:
        print("No contacts found.")
    else:
        for c in found:
            print(f"\n{c['name']} | 📞 {c['phone']} | ✉️ {c['email']} | 🏠 {c['address']}")

def update_contact():
    view_contacts()
    index = int(input("Enter contact number to update: ")) - 1
    if 0 <= index < len(contacts):
        print("Leave field blank to keep current value.")
        c = contacts[index]
        c['name'] = input(f"Name ({c['name']}): ") or c['name']
        c['phone'] = input(f"Phone ({c['phone']}): ") or c['phone']
        c['email'] = input(f"Email ({c['email']}): ") or c['email']
        c['address'] = input(f"Address ({c['address']}): ") or c['address']
        save_contacts(contacts)
        print("✅ Contact updated.")
    else:
        print("Invalid selection.")

def delete_contact():
    view_contacts()
    index = int(input("Enter contact number to delete: ")) - 1
    if 0 <= index < len(contacts):
        confirm = input(f"Delete {contacts[index]['name']}? (y/n): ")
        if confirm.lower() == 'y':
            contacts.pop(index)
            save_contacts(contacts)
            print("🗑️ Contact deleted.")
    else:
        print("Invalid selection.")

def menu():
    print("\n📒 Contact Book")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

contacts = load_contacts()

while True:
    menu()
    choice = input("Choose an option (1-6): ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        update_contact()
    elif choice == '5':
        delete_contact()
    elif choice == '6':
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please select from 1 to 6.")
