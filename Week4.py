# #dictionary object mapping
# #capital_to_country = {
#  #   "Nigeria": "Abuja",
#   #  "Ghana": "Accra",
#    # "Kenya": "Nairobi"
# #}

# #print(capital_to_country)
# #print(type(capital_to_country))

# #person = {
#  #   "name": ["Lukman", "Alice", "Lukman", "Bola", "James"],
#   #  "age": [25, 18, 20, 25, 24],
#    # "gender": ["Male", "Female", "Male", "Female", "Male"],
#     #"address": {
#      #   "city": ["Osogbo", "Ikeja", "Osogbo", "Kano", "Owerri"],
#       #  "state": ["Osun", "Lagos", "Osun", "Kano", "Imo"]
#     #},
# #"account": ("7453456578", "5647383754", "9089876758")
# #}

# #print(person)

# #school = {
#  #   "name": "Police boarding school",                      
#   #  "school_1": {
#   #      "teachers": ["Mr Ajala", "Mr Emmanuel", "Miss precious", "Mrs Ajayi"],
#    #     "students": ["Jamal", "Holiness", "James", "Best"] 
#     #},
#     #"school_2": {
#      #   "teahers": ["Mr Ajala", "Mr Emmanuel", "Miss precilia", "Mrs Ajayi"],
#       #  "students": ["Emmanuel", "Jamaldeen", "Praise", "Peace"]
#     #}
# #}
# #print(school)


# #CRUD operation
# #create operation  
# #person["height"] = [30.50, 25.50, 18.30, 26.89]
# #school["school_1"]["subject"] = ["Mathematics", "Biology", "Economics", "English"]
# #school["address"] = "zone 3 Ayekale"
# #print(person)
# #print(school)

# #retrieve operation
# #print(person["name"][3])
# #print(person["address"]["city"][2])
# #print(school["school_1"]["teachers"][0])
# #print(person.get("account"))
# #print(person.get('age'))

# #update operation
# #school["school_2"]['students'][0] = "Smith Emmanuel"
# #school.update({"name": "Police boarding school Akure"})
# #print(school)

# #delete operation
# #del person["account"]
# #person.pop("age")
# #print(person)

# #looping over a dictionary object
# user = {
#     "name": "Lukman",
#     "role": "softwre engineer",
#     "country": "Nigeria",
# }

# for key in user:
#     print(key)

# for values in user.values():
#     print(values)

# for key, value in user.items():
#     print(f"{key}:{values}")

# print(user)

# user.setdefault("city", "Osogbo")

# print(user)

# user.clear()
# print(user)

# #dictionary comprehension
# statement = {x: x**3 for x in range(1, 20)}
# print(statement)

# statement1 = {x: x for x in range(1, 20)if x % 2 == 0}
# print(statement1)

# def greet():
#     print("How are you?")

# greet()

# def welcome():
#     return "Welcome to class"

# print(welcome())



# def greet_1(name, age):
#     return f"Hello {name}, you are {age} years old"

# print(greet_1("Emmanuel", 21))

# #build a simple calculator
# def add(x, y):
#     return x + y

# def subtract(x, y):
#     return x - y

# def multiply(x, y):
#     return x * y

# def division(x, y):
#     if y == 0:
#         return "Zero Division Error"
#     else:
#         x / y     

# def calculator():
#     while True:
#         print("/------Simple calculator------")
#         print("1. Addition")
#         print("2. Subtraction")
#         print("3. Multiplication")
#         print("4. Division")
#         print("5. Type (q) to quit the program")

#         choice = input("Enter your calculation choice: ")

#         if choice in ("1", "2", "3", "4"):
#             num1 = float(input("Enter your first number: "))
#             num2 = float(input("Enter your second number: "))

#         if choice == "1":
#             print(f"Addition of {num1} and {num2} is {add(num1, num2)}")
#         elif choice == "2":
#             print(f"Subtraction of {num1} and {num2} is {subtract(num1, num2)}")
#         elif choice == "3":
#             print(f"Multiplication of {num1} and{num2} is {multiply(num1, num2)}")
#         elif choice == "4":
#             print(f"Division of {num1} and {num2} is {divide(num1, num2)}")
#         elif choice == "q":
#             print("Gopd bye!")
#             break
#         else:
#             print("invalid number")
# calculator()


#Working with modules
# import math
# import datetime
# import random
# from calculator import add, subtract
# num = 100
# print(math.sqrt(num))
# print(math.factorial(5))
# print(math.pi)

# from math import sqrt
# print(sqrt(50))

# date = datetime.date.today()
# print(date)

# generate_num = random.randint(1, 20)
# print(generate_num)

# generate_num2 = random.randint(00000, 99999)
# print(generate_num2)

# food_roaster = ["beans", "rice", "cassava", "yam", "no food for you today","go and sleep", "bread and tea"]

# generate_food = random.choice(food_roaster)
# if generate_food in ("beans", "rice", "cassava", "yam", "bread and tea"):
#     print(f"You are can eat '{generate_food}' today.")
# elif generate_food in ("no food for you today"):
#     print(f"Hey buddy '{generate_food}'")
# else:
#     print(f"The system is busy '{generate_food}'")        


# print(add(10, 20))
# print(subtract(30, 20))

# #Error handling 
# #print("Before error")
# #10/0
# #print("Zero Division error")

# try:
#     number = int("ABC")
#     print(number)
# except:
#     print("You are passing a wrong data.")

# try:
#     divide = 10 / 2
#     print(divide)
# except ZeroDivisionError:
#     print("You can't divide by zero")

# try:
#     number = int('21')
# except ZeroDivisionError:
#     print("You can't divide by zero")
# except ValueError:
#     print("Invalid conversation interger")
# else:    
#     print(f"The program runs successful {21}")
# finally:
#     print("The program executed successfully")

# def withdraw(amount):
#     if amount < 0:
#         raise ValueError("You can't withdraw less than error")
#     return f"You withdraw an amount of {amount}"    

# try:
#     withdraw(-1000)
# except ValueError as e:
#     print(f"An eeror occured: {e}")


#file object in python
# file = open("test.txt", "a")
# file.write("Hello! I'm learning python")
# file.writelines("I will see you next week \n I need to go to the market")

# file_read = open("test.txt", 'r')
# #file_content = file_read.read()
# file_readlines = file_read.readlines()
# file_readline = file_read.readline()
# print(file_readlines)
# #print(file_content)
# print(file_readline)
# file_read.close()


# with open("test.txt", "r") as file:
#     print(file.read())

# with open("test.txt", "a") as file:
#     file.write("\nAppend new line to file object")



# #mini project for student gradebook
# def add_student_grade(filename, name, grade):
#     with open(filename, "w") as file:
#         file.write(f"student: {name} with grade of {grade} added successfully")
    

# def search_student_name_grade(filename, name):
#     found = False
#     try:
#         with open("grade_book.txt", "r") as file:
#             for line in file:
#                 student_name, grade = line.script().split(",")
#                 if student_name.lower() == name.lower():
#                     found = True
#                     print(f"Student found: {name} -> {grade}")
#             if not found:
#                 print("Student not found")         
#     except FileNotFoundError:
#         print("File not found.")

# def main():
#     filename = "grade_book.txt"

#     while True:
#         print("/---- Student Grade Book Menu----/")
#         print("1. Add student name and grade")
#         print("2. Search Student name")
#         print("3. Type (x) to cancel program")

#         choice = input("Enter your choice")

#         if choice == "1":
#             student_name = input("Enter student name: ")
#             grade = input("Enter student grade: ")
#             add_student_grade(filename, student_name, grade)
#         elif choice == "2":
#             search_name = input("Enter student name: ")
#             search_student_name_grade(filename, search_name)
#         elif choice == "x":
#             print("Thank you for using student grade system, Goodbye")
#         else:
#             print("Invalid choices. Try again.")

# main()


#Week4 assignment
#To-Do list
FILENAME = "task.txt"
file = open("tast.txt", "a")
import os
def load_tasks():
    tasks= []
    if os.path.exist:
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




























































































































































































































