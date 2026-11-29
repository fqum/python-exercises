try:
    with open("names.txt") as f:
        lines = f.readlines()
except FileNotFoundError:
    print("names.txt not found - run write_file.py first")
else:
    for line in lines:
        print(line.strip())
    print("Total:", len(lines))
