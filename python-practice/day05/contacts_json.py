import json
import os

FILE = "contacts.json"

if os.path.exists(FILE):
    with open(FILE) as f:
        contacts = json.load(f)
else:
    contacts = {}

while True:
    action = input("add / find / list / quit: ")
    if action == "add":
        name = input("Name: ")
        contacts[name] = input("Phone: ")
        with open(FILE, "w") as f:
            json.dump(contacts, f, indent=2)
        print("Saved")
    elif action == "find":
        name = input("Name: ")
        print(contacts.get(name, "Not found"))
    elif action == "list":
        for name, phone in contacts.items():
            print(name, "-", phone)
    elif action == "quit":
        break
    else:
        print("Unknown action")
