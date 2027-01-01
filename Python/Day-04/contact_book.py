import json

try:
    with open("contacts.json", "r") as f:
        contact = json.load(f)
except FileNotFoundError:
    contact = {}                

def save_contacts():
    with open("contacts.json", "w") as f:
        json.dump(contact, f, indent=4)

while True:
    print("\n1. ADD  2. SEARCH  3. DELETE  4. EXIT")
    choice = input("Enter a number: ")

    if choice == "1":
        name = input("Enter name: ")
        number = input("Enter number: ")
        contact[name] = number
        save_contacts()
        print("Saved")

    elif choice == "2":
        name = input("Enter name to search: ")
        if name in contact:
            print(name, ":", contact[name])
        else:
            print("Not found")

    elif choice == "3":
        name = input("Enter name: ")
        if name in contact:
            del contact[name]
            save_contacts()
            print("Deleted")
        else:
            print("Not found")

    elif choice == "4":
        break

    else:
        print("Choose between 1 to 4")