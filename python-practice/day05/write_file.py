names = ["Ali", "Sara", "Omar"]

with open("names.txt", "w") as f:
    for name in names:
        f.write(name + "\n")

print("Saved", len(names), "names")
