
import json
import os

DATA_FILE = "tasks.json"
VALID_PRIORITIES = ["low", "medium", "high"]

class Task:
    def __init__(self, title, priority, due_date, done=False):
        self.title = title
        self.priority = priority
        self.due_date = due_date
        self.done = done

    def to_dict(self):
        return {
            "title": self.title,
            "priority": self.priority,
            "due_date": self.due_date,
            "done": self.done,
        }

    def __str__(self):
        status = "Done" if self.done else "Pending"
        due = self.due_date if self.due_date else "No due date"
        return f"[{status}] {self.title} (Priority: {self.priority}, Due: {due})"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        tasks = []
        for item in data:
            tasks.append(Task(item["title"], item["priority"], item["due_date"], item["done"]))
        return tasks
    except (json.JSONDecodeError, KeyError):
        print("Warning: tasks.json was corrupted. Starting fresh.")
        return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump([t.to_dict() for t in tasks], f, indent=2)

def add_task(tasks):
    title = input("Task title: ").strip()
    if title == "":
        print("Title cannot be empty.")
        return

    priority = input("Priority (low/medium/high): ").strip().lower()
    if priority not in VALID_PRIORITIES:
       
        try:
            raise ValueError(f"Priority must be low, medium or high. Got '{priority}'")
        except ValueError as e:
            print(f"Error: {e}")
            return

    due_date = input("Due date (YYYY-MM-DD) [optional, press Enter to skip]: ").strip()

    new_task = Task(title, priority, due_date, done=False)
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Added: {new_task}")


def view_tasks(tasks, sort_by_priority=False):
    if len(tasks) == 0:
        print("No tasks yet.")
        return

    task_list = tasks
    if sort_by_priority:
        order = {"high": 0, "medium": 1, "low": 2}
        task_list = sorted(tasks, key=lambda t: order[t.priority])

    for i, task in enumerate(task_list, start=1):
        print(f"{i}. {task}")

def mark_done(tasks):
    view_tasks(tasks)
    if len(tasks) == 0:
        return
    try:
        choice = int(input("Enter task number to mark as done: "))
        tasks[choice - 1].done = True
        save_tasks(tasks)
        print("Marked as done.")
    except (ValueError, IndexError):
        print("Invalid task number.")

def delete_task(tasks):
    view_tasks(tasks)
    if len(tasks) == 0:
        return
    try:
        choice = int(input("Enter task number to delete: "))
        removed = tasks.pop(choice - 1)
        save_tasks(tasks)
        print(f"Deleted: {removed.title}")
    except (ValueError, IndexError):
        print("Invalid task number.")

def run():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add task")
        print("2. View all tasks")
        print("3. View tasks sorted by priority")
        print("4. Mark task as done")
        print("5. Delete task")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            view_tasks(tasks, sort_by_priority=True)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option, please choose 1-6.")


if __name__ == "__main__":
    run()