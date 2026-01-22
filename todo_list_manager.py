# Simple To-Do List Manager
# Author: Olamide

tasks = []

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added successfully.\n")

def view_tasks():
    if not tasks:
        print("No tasks available.\n")
    else:
        print("\nTo-Do List:")
        for index, task in enumerate(tasks, start=1):
            print(index, task)
        print()

def remove_task():
    view_tasks()
    if tasks:
        task_number = int(input("Enter task number to remove: "))
        if 1 <= task_number <= len(tasks):
            tasks.pop(task_number - 1)
            print("Task removed successfully.\n")
        else:
            print("Invalid task number.\n")

while True:
    print("To-Do List Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Exiting To-Do List Manager.")
        break
    else:
        print("Invalid option. Try again.\n")
