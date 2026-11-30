
import json
import os

FILE_NAME = "tasks.json"


# Load tasks from the JSON file
def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)

            if isinstance(tasks, list):
                return tasks

            print("Invalid task file format. Starting with an empty list.")
            return []

    except (json.JSONDecodeError, OSError) as error:
        print(f"Error loading tasks: {error}")
        return []


# Save tasks to the JSON file
def save_tasks(tasks):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(tasks, file, indent=4)

        return True

    except OSError as error:
        print(f"Error saving tasks: {error}")
        return False


# Add a new task
def add_task(tasks):
    task_name = input("\nEnter your task: ").strip()

    if not task_name:
        print("Task cannot be empty!")
        return

    task = {
        "title": task_name,
        "completed": False
    }

    tasks.append(task)

    if save_tasks(tasks):
        print("Task added successfully!")


# View all tasks
def view_tasks(tasks):
    print("\n========== YOUR TASKS ==========")

    if not tasks:
        print("No tasks available!")
        return

    for index, task in enumerate(tasks, start=1):
        if task["completed"]:
            status = "Completed"
            symbol = "✓"
        else:
            status = "Pending"
            symbol = " "

        print(f"{index}. [{symbol}] {task['title']} - {status}")

    print("================================")


# Mark a task as completed
def complete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_number = int(input("\nEnter task number to complete: "))

        if 1 <= task_number <= len(tasks):
            task = tasks[task_number - 1]

            if task["completed"]:
                print("This task is already completed!")
            else:
                task["completed"] = True

                if save_tasks(tasks):
                    print("Task marked as completed!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Delete a task
def delete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_number = int(input("\nEnter task number to delete: "))

        if 1 <= task_number <= len(tasks):
            deleted_task = tasks.pop(task_number - 1)

            if save_tasks(tasks):
                print(f"Task '{deleted_task['title']}' deleted successfully!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Display the main menu
def display_menu():
    print("\n" + "=" * 35)
    print("       TO-DO LIST MANAGER")
    print("=" * 35)
    print("1. Add a New Task")
    print("2. View All Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete a Task")
    print("5. Exit")
    print("=" * 35)


# Main program
def main():
    tasks = load_tasks()

    print("\nWelcome to the To-Do List Manager!")

    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("\nYour tasks have been saved.")
            print("Thank you for using To-Do List Manager!")
            break

        else:
            print("\nInvalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
