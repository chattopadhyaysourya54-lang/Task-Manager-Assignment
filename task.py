FILE = "tasks.txt"

def add_task(task):
    with open(FILE, "a") as f:
        f.write(task + "\n")


def view_tasks():
    try:
        with open(FILE, "r") as f:
            tasks = f.readlines()

        if len(tasks) == 0:
            print("No tasks found.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task.strip()}")

    except FileNotFoundError:
        print("No tasks found.")


def delete_task(number):
    try:
        with open(FILE, "r") as f:
            tasks = f.readlines()

        if number <= len(tasks):
            tasks.pop(number - 1)

            with open(FILE, "w") as f:
                f.writelines(tasks)

            print("Task deleted successfully.")
        else:
            print("Invalid task number.")

    except FileNotFoundError:
        print("No tasks found.")