# todo_list.py
print("========== TO-DO LIST ==========")
print("Welcome! Manage your daily tasks easily.\n")

FILENAME = "tasks.txt"

# --- Load tasks from file ---
def load_tasks():
    try:
        with open(FILENAME, "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []

# --- Save tasks to file ---
def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# --- Main features ---
def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task(tasks):
    task = input("\nEnter a new task: ")
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added!")

def remove_task(tasks):
    view_tasks(tasks)
    if tasks:
        try:
            num = int(input("Enter task number to remove: "))
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"❌ '{removed}' removed.")
        except (ValueError, IndexError):
            print("Invalid number!")

def mark_done(tasks):
    view_tasks(tasks)
    if tasks:
        try:
            num = int(input("Enter task number to mark as done: "))
            tasks[num - 1] += " ✅ (Done)"
            save_tasks(tasks)
            print("🎉 Task marked as done!")
        except (ValueError, IndexError):
            print("Invalid number!")

# --- Menu ---
def show_menu():
    print("\nChoose an option:")
    print("1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Mark task as done")
    print("5. Exit")

# --- Main program ---
tasks = load_tasks()

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        view_tasks(tasks)
    elif choice == "2":
        add_task(tasks)
    elif choice == "3":
        remove_task(tasks)
    elif choice == "4":
        mark_done(tasks)
    elif choice == "5":
        print("Goodbye 👋")
        break
    else:
        print("Invalid choice! Try again.")