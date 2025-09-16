#variables with python
age = 20 
first_name = "Adeola"
name = "James"

name1 = "James"

_ = 40

_range = 100

# else = 60
# if = 50.50

name, age, height = "Ade", 20, 25.25

print(name)
print(age)
print(height)

#working with string
text = "I'm learning python"
text2 = 'I will see you soon'

paragraph_text = """This is multiline 
pyython programming language. And is a good programming
language to learn for beginners and professionl. It also
have a large community."""

print(text)
print(text2)
print(paragraph_text)

#string indexing
print(text[3])

name2 = "Ademola"
print(name2[4])

print(text[0:13])
print(text)
print(text[4:10])

#priint(text[25])

print(text[-1])
print(text[-4])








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

def remove_task(tasks):
    view_tasks(tasks)
    if tasks:
        num = int(input("Enter task number to mark completed: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1] = tasks[num - 1] + 























































































































































































