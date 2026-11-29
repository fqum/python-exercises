import json

student = {"name": "Sara", "grades": [90, 85, 92], "active": True}

with open("student.json", "w") as f:
    json.dump(student, f, indent=2)

with open("student.json") as f:
    loaded = json.load(f)

print(loaded["name"], sum(loaded["grades"]) / len(loaded["grades"]))
