
# #Week4 assignment
# FILENAME = "task.txt"

# def load_tasks():
#     try:
#         with open(FILENAME, "r") as f:
#             return [line.strip() for line in f.readlines()]
#     except FileNotFoundError:
#         return []      

# def save_tasks(tasks):
#     with open(FILENAME, "w") as f:
#         for task in tasks:
#             f.write(task + "\n")

# def view_task(tasks):
#     if not tasks:
#         print("No task found.")
#     else:
#         print("\nYour To-Do list:")
#         for i, task in enumerate(tasks, 1):
#             print(f"{i}. {task}")

# def add_task(tasks):
#     task = input("Enter a new task: ") 
#     task.append(task)
#     print(f"Task '{task}' added.")


FILENAME = "task.txt"
file = open("tast.txt", "a")
import os
def load_tasks():
    tasks= []
    if os.path.exists:
        with open(FILENAME, "r") as file:
            for line in file:
                task, status = line.script("|")
                tasks.append({"task": task, "completed": status == "True"})
    return tasks             

#save tasks
def save_tasks(task):
    with open(FILENAME, "w") as file:
        for t in tasks:
            file.write(f"{t['task']}|{t['completed']}\n")

#show all tasks
def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.\n")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            status = "Yes" if tasks["completed"] else "No"
            print(f"{i}. {tasks['task']} [completed: {status}]")
                 
#Add a tasks
def add_tasks(tasks):
    task = input("Enter new task: ")
    tasks.append({"task": task, "completed": False})
    print("Task added!\n")

#remove a task 
def remove_task(tasks):
    show_tasks(tasks)
    try:
        num = int(input("Enter task number to mark completed: "))
        tasks[num - 1]["completed"] = True
        print("Task marked as completed! \n")
    except (ValueError, IndexError):
        print("Invalid choice.\n")    

#main program
def main():
    tasks = load_tasks()
    while True:
        print("=== To-Do List Menu ===")
        print("1. View tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Mark task completed")
        print("5. Exist")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks) 
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            mark_completed(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break               
        else:
            print("Invalid choice, try again.\n") 

main()





































