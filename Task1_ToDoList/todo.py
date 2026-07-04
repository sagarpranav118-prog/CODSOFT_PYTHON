# To-Do List Application
# CodSoft Python Internship - Task 1

tasks = []

while True:

    print("\n" + "=" * 40)
    print("       TO-DO LIST APPLICATION")
    print("=" * 40)

    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":

        if not tasks:
            print("No tasks available.")

        else:
            print("\nYour Tasks:")

            for index, task in enumerate(tasks, start=1):

                status = "✓ Completed" if task["completed"] else "✗ Pending"

                print(f"{index}. {task['task']} - {status}")

    elif choice == "2":

        task = input("Enter new task: ")

        tasks.append({
            "task": task,
            "completed": False
        })

        print("Task added successfully!")

    elif choice == "3":

        if not tasks:
            print("No tasks available.")

        else:

            print("\nYour Tasks:")

            for index, task in enumerate(tasks, start=1):

                status = "✓ Completed" if task["completed"] else "✗ Pending"

                print(f"{index}. {task['task']} - {status}")

            try:

                task_number = int(
                    input("\nEnter task number to mark as completed: ")
                )

                if 1 <= task_number <= len(tasks):

                    tasks[task_number - 1]["completed"] = True

                    print("Task marked as completed!")

                else:
                    print("Invalid task number.")

            except ValueError:
                print("Please enter a valid number.")

    elif choice == "4":

        if not tasks:
            print("No tasks available.")

        else:

            print("\nYour Tasks:")

            for index, task in enumerate(tasks, start=1):

                status = "✓ Completed" if task["completed"] else "✗ Pending"

                print(f"{index}. {task['task']} - {status}")

            try:

                task_number = int(
                    input("\nEnter task number to delete: ")
                )

                if 1 <= task_number <= len(tasks):

                    deleted_task = tasks.pop(task_number - 1)

                    print(
                        f"Task '{deleted_task['task']}' deleted successfully!"
                    )

                else:
                    print("Invalid task number.")

            except ValueError:
                print("Please enter a valid number.")

    elif choice == "5":
        print("Thank you for using To-Do List App!")
        break

    else:
        print("Invalid choice. Please try again.")