
#Week4 assignment
FILENAME = "task.txt"

def load_tasks():
    try:
        with open(FILENAME, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []      

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def view_task(tasks):
    if not tasks:
        print("No task found.")
    else:
        print("\nYour To-Do list:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task(tasks):
    task = input("Enter a new task: ") 
    task.append(task)
    print(f"Task '{task}' added.")

