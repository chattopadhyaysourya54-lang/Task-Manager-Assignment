from task import add_task, view_tasks, delete_task

while True:
    print("\n===== TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        add_task(task)
        print("Task added.")

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        view_tasks()
        num = int(input("Enter task number to delete: "))
        delete_task(num)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")