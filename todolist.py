tasks = []

def add_task(task):
    tasks.append(task)

def show_tasks():
    if not tasks:
        print("No tasks yet!")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

while True:
    print("\n1. Add Task\n2. Show Tasks\n3. Exit")
    choice = input("Choose: ")

    if choice == '1':
        add_task(input("Enter task: "))
    elif choice == '2':
        show_tasks()
    elif choice == '3':
        break
    else:
        print("Invalid choice")