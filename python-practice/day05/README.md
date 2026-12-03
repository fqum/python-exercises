# Day 5: Files, JSON and Modules

## Topics

- Opening and closing files with `with open(...)`
- Write mode (`w`) and append mode (`a`)
- Reading file contents
- Handling a missing file with `FileNotFoundError`
- Saving and loading JSON
- Importing functions from another Python module
- `if __name__ == "__main__"`

## Exercises

| File | Exercise |
|---|---|
| `write_file.py` | Write a list of names to a text file |
| `read_file.py` | Read the names file and handle the case where it does not exist |
| `notes.py` | Append notes to a file and display them with `enumerate()` |
| `json_save.py` | Save and load a dictionary using JSON |
| `my_math.py` / `use_math.py` | Create and import a small custom module |
| `contacts_json.py` | Build a contact book that saves data between runs |

## Run

From the repository root:

```bash
cd python-practice/day05
python3 write_file.py
```

Run `read_file.py` after `write_file.py` to read the file created by the first exercise. Replace the filename to run another exercise.

## Important

These exercises create files such as `names.txt`, `notes.txt`, `student.json`, and `contacts.json` in the current working directory. Run them from this folder so their data stays here.
