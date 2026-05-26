tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.")
    else:
        print("\n===== YOUR TASKS =====")

        for i, task in enumerate(tasks, start=1):
            status = "Completed" if task["done"] else "Pending"
            print(f"{i}. {task['name']} - {status}")


while True:

    print("\n===== TO-DO LIST MENU =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Completed")
    print("4. Remove Task")
    print("5. Exit")

    choice = input("Enter choice: ")

    # Add Task
    if choice == "1":
        task_name = input("Enter task: ")

        tasks.append({
            "name": task_name,
            "done": False
        })

        print("Task added successfully!")

    # View
    elif choice == "2":
        show_tasks()

    # Complete
    elif choice == "3":

        show_tasks()

        num = int(input("Enter task number: "))

        if 1 <= num <= len(tasks):
            tasks[num-1]["done"] = True
            print("Task marked completed.")
        else:
            print("Invalid task number")

    # Delete
    elif choice == "4":

        show_tasks()

        num = int(input("Enter task number to remove: "))

        if 1 <= num <= len(tasks):
            removed = tasks.pop(num-1)
            print("Removed:", removed["name"])
        else:
            print("Invalid task number")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice")