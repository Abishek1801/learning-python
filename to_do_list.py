# Simple to-do-list Manager

# Simple To-Do List Manager using file handling

TODO_FILE = r"C:\Users\DELL\OneDrive\Desktop\Personal\ME\todo.txt"

# Helper to read tasks from file
def read_tasks():
    tasks = []
    try:
        with open(TODO_FILE, "r") as file:
            for line in file:
                task, status = line.strip().split(" | ")
                tasks.append({"task": task, "status": status})
    except FileNotFoundError:
        # File doesn't exist yet
        open(TODO_FILE, "w").close()
    return tasks

# Helper to write tasks to file
def write_tasks(tasks):
    with open(TODO_FILE, "w") as file:
        for task in tasks:
            file.write(f"{task['task']} | {task['status']}\n")

# Show all tasks
def view_tasks():
    tasks = read_tasks()
    if not tasks:
        print("📭 No tasks found.")
    else:
        print("\n📋 To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['task']} - {task['status']}")

# Add a new task
def add_task():
    task = input("Enter your task: ")
    tasks = read_tasks()
    tasks.append({"task": task, "status": "Not Done"})
    write_tasks(tasks)
    print("✅ Task added!")

# Mark task as done
def mark_done():
    tasks = read_tasks()
    view_tasks()
    try:
        task_no = int(input("Enter task number to mark as done: "))
        if 1 <= task_no <= len(tasks):
            tasks[task_no - 1]["status"] = "Done"
            write_tasks(tasks)
            print("🎉 Task marked as done!")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

# Delete a task
def delete_task():
    tasks = read_tasks()
    view_tasks()
    try:
        task_no = int(input("Enter task number to delete: "))
        if 1 <= task_no <= len(tasks):
            removed = tasks.pop(task_no - 1)
            write_tasks(tasks)
            print(f"🗑️ Task '{removed['task']}' deleted.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

# Main menu
def main():
    while True:
        print("\n🔧 To-Do List Manager")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("👋 Exiting... Have a productive day!")
            break
        else:
            print("❌ Invalid option. Try again.")

# Run the app
main()

