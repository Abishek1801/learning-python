todo_file = r"C:\Users\DELL\OneDrive\Desktop\Personal\ME\todo.txt"

def read_tasks():
    tasks = []
    try:
        with open(todo_file, "r") as file:
            for line in file:
                task, status = line.strip().split(" | ")
                tasks.append({"task": task, "status": status})
    except FileNotFoundError:
        open(todo_file, "w").close()
    return tasks

def write_tasks(tasks):
    with open(todo_file, "w") as file:
        for task in tasks:
            file.write(f"{task['task']} | {task['status']}\n")

def view_tasks():
    tasks = read_tasks()
    if not tasks:
        print("Nothing here, no tasks")
    else:
        print("\n To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}, {task['task']} - {task['status']}")

def add_task():
    task = input("Enter your task: ")
    tasks = read_tasks()
    tasks.append({"task": task, "status": "Not Done"})
    write_tasks(tasks)
    print("Task added!")

