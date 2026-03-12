import json

contacts = []
phone_numbers = set()
menu = ["Add contact", "view contacts", "delete contacts", "search", "Quit"]


def no_contacts():
    if not contacts:
        print("no contacts yet")
        return


def add_contact():
    name = input("name: ")
    phone = input("phone: ")

    if phone in phone_numbers:
        print("That number already exists\n")
        return
    email = input("Email: ")
    contact = {"name": name, "phone": phone, "email": email, }
    contacts.append(contact)
    phone_numbers.add(phone)
    print(f"{name} was added")
    print(contact)
    return


def view_all():
    if not contacts:
        print("no contacts yet")
    print("\n ====ALL CONTACTS====")
    for i, c in enumerate(contacts, 1):
        print(f"{i}.{c}")


def delete():
    if not contacts:
        print("no contacts yet")
        return
    for i, c in enumerate(contacts, 1):
        print(f"{i}.{c}")
    num = input("enter index number of contact you want to delete: ")
    if int(num) < 0 or int(num) > len(contacts):
        print("invalid number, try again")
        return
    deleted = int(num)-1
    contacts.pop(deleted)
    print("number", num, "was deleted")


def search():
    if not contacts:
        print("no contacts yet")
        return
    query = input("search by name: ")
    results = [c for c in contacts if query.lower() in c["name"].lower()]
    if results:
        for c in results:
            print("|".join(c.values()))
    else:
        print("no matches found")


def Quit_app():
    print("contact manager--Terminated")
    return


while True:
    print("\nwelcome to your contact manager")
    for i, x in enumerate(menu, 1):
        print(f"{i}.{x}")
    choice = input("input index number to continue(1-5): ")
    if choice == "1":
        add_contact()
        continue
    elif choice == "2":
        view_all()
    elif choice == "3":
        delete()
    elif choice == "4":
        search()
    elif choice == "5":
        Quit_app()
        break
    else:
        print("Thats not a vaid number")
        continue
