tasks = []

def show_menu():
    print("----MENU-----")
    print("1) Add_task")
    print("2) View_task")
    print("3) Remove task")
    print("4) Mark_done")
    print("5) Exit")

def add_task():
    task=input("Enter a task to be added: ")
    tasks.append({"task":task, "done":False})
    print(f"Task{task} is done")


def view_task():
    if not tasks:

        print("There are no tasks added yet!")
        return
    print("\nYour tasks")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Not Done"
        print(f"{index}. {task['task']} [{status}]")

def mark_done():
    view_task()
    if not tasks:
        return
    try:
        index = int(input("Ente the task to be marked as done: ")) - 1
        if 0<= index <=len(tasks):
            tasks[index]["done"]=True
            print("Marked as done")
        else:
            print("Enter a valid number")
    except ValueError:
        print("Enter the correct value")

def remove_task():
    view_task()
    if not tasks:
        return
    try:

        index = int(input("Enter the task to be removed: " )) - 1
        if 0<= index <= len(tasks):
            removed = tasks.pop(index)
            print(f"{removed} has been removed")
        else:
            print("invalid number")
    except ValueError:
        print("Enter the correct value")
    

while True:
    show_menu()
    choice = int(input("Enter an option(1-5): "))
    if choice == 1:
        add_task()
    elif choice == 2:
        view_task()
    elif choice == 4:
        mark_done()
    elif choice == 3:
        remove_task()
    elif choice == 5:
        print("Thank you, Goodbye")
        break
    else:
        print("enter the correct value")

        