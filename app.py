def task():
    tasks = []  # empty list
    print("--------WELCOME TO THE MANAGEMENT APP--------")

    while True:
        try:
            total_task = int(input("Enter how many tasks you want to add: "))
            if total_task < 0:
                print("Please enter a non-negative number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    for i in range(1, total_task + 1):
        task_name = input(f"Enter task {i}: ").strip()
        if task_name:
            tasks.append(task_name)
        else:
            print("Empty task skipped.")

    print("Today's tasks:")
    for index, item in enumerate(tasks, start=1):
        print(f"{index}. {item}")

    while True:
        try:
            operation = int(input("\nChoose an option:\n1-Add\n2-Update\n3-Delete\n4-View\n5-Exit\n"))
        except ValueError:
            print("Invalid input. Please enter a number from 1 to 5.")
            continue

        if operation == 1:
            add = input("Enter task you want to add: ").strip()
            if add:
                tasks.append(add)
                print(f"Task '{add}' has been successfully added.")
            else:
                print("Empty task was not added.")

        elif operation == 2:
            if not tasks:
                print("No tasks available to update.")
                continue
            updated_val = input("Enter the exact task name you want to update: ").strip()
            if updated_val in tasks:
                up = input("Enter new task: ").strip()
                if up:
                    ind = tasks.index(updated_val)
                    tasks[ind] = up
                    print(f"Task '{updated_val}' has been updated to '{up}'.")
                else:
                    print("Empty task was not saved.")
            else:
                print("Task not found.")

        elif operation == 3:
            if not tasks:
                print("No tasks available to delete.")
                continue
            del_val = input("Which task do you want to delete? ").strip()
            if del_val in tasks:
                tasks.remove(del_val)
                print(f"Task '{del_val}' has been deleted.")
            else:
                print("Task not found.")

        elif operation == 4:
            if tasks:
                print("Current tasks:")
                for index, item in enumerate(tasks, start=1):
                    print(f"{index}. {item}")
            else:
                print("No tasks to display.")

        elif operation == 5:
            print("Closing the program....")
            break

        else:
            print("Invalid option. Please enter a number from 1 to 5.")


task()