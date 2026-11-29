while True:
    note = input("Note (q to quit): ")
    if note == "q":
        break
    with open("notes.txt", "a") as f:
        f.write(note + "\n")

print("--- All notes ---")
try:
    with open("notes.txt") as f:
        for i, line in enumerate(f, start=1):
            print(f"{i}. {line.strip()}")
except FileNotFoundError:
    print("No notes yet")
