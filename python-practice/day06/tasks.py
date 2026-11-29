import json
import os

FILE = "tasks.json"


def load_tasks():
    if os.path.exists(FILE):
        with open(FILE) as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks, title):
    new_id = max((t["id"] for t in tasks), default=0) + 1
    task = {"id": new_id, "title": title, "done": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added: {title}")


def list_tasks(tasks):
    if not tasks:
        print("No tasks yet")
        return
    for t in tasks:
        mark = "x" if t["done"] else " "
        print(f"[{mark}] {t['id']}. {t['title']}")


def find_task(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None


def complete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    if task is None:
        print("Task not found")
        return
    task["done"] = True
    save_tasks(tasks)
    print(f"Done: {task['title']}")


def delete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    if task is None:
        print("Task not found")
        return
    tasks.remove(task)
    save_tasks(tasks)
    print(f"Deleted: {task['title']}")


def read_id():
    try:
        return int(input("Task id: "))
    except ValueError:
        print("Please enter a number")
        return None


def main():
    tasks = load_tasks()
    while True:
        action = input("add / list / done / delete / quit: ").strip().lower()
        if action == "add":
            title = input("Title: ").strip()
            if title:
                add_task(tasks, title)
            else:
                print("Title cannot be empty")
        elif action == "list":
            list_tasks(tasks)
        elif action == "done":
            task_id = read_id()
            if task_id is not None:
                complete_task(tasks, task_id)
        elif action == "delete":
            task_id = read_id()
            if task_id is not None:
                delete_task(tasks, task_id)
        elif action == "quit":
            print("Bye")
            break
        else:
            print("Unknown action")


if __name__ == "__main__":
    main()
