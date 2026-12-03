# Day 6: Task Manager (CLI)

A command-line task manager that saves tasks in `tasks.json`.

## Run

From the repository root:

```bash
cd python-practice/day06
python3 tasks.py
```

Run the program from this folder because the data file path is relative to the current working directory.

## Commands

| Command | Description |
|---|---|
| `add` | Add a new task |
| `list` | Show all tasks (`[x]` means done) |
| `done` | Mark a task as done by ID |
| `delete` | Delete a task by ID |
| `quit` | Exit the program |

## Concepts used

Functions, lists, dictionaries, JSON files, `try` / `except`, and `if __name__ == "__main__"`.

## Current learning-project limitations

- The program expects the JSON file to contain valid task data.
- Invalid numeric input is handled, but other file or data errors are not handled yet.

These are possible future improvements as I learn more about validation and testing.
