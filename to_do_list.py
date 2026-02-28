def show_menu():
    print("\n====== TO-DO LIST APP ======")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")


def choose_day():
    days = ["Monday", "Tuesday", "Wednesday", "Thursday",
            "Friday", "Saturday", "Sunday"]
    
    for i, day in enumerate(days, start=1):
        print(f"{i}. {day}")
    
    try:
        choice = int(input("Choose a day: "))
        if 1 <= choice <= 7:
            return days[choice - 1]
        else:
            print("Invalid day number.")
            return None
    except ValueError:
        print("Please enter a number.")
        return None


todo = {
    "Monday": [],
    "Tuesday": [],
    "Wednesday": [],
    "Thursday": [],
    "Friday": [],
    "Saturday": [],
    "Sunday": []
}


while True:
    show_menu()
    option = input("Select option: ")

    if option == "1":  # Add Task
        day = choose_day()
        if day:
            task = input("Enter task: ")
            todo[day].append(task)
            print("Task added successfully!")

    elif option == "2":  # View Tasks
        day = choose_day()
        if day:
            print(f"\nTasks for {day}:")
            if todo[day]:
                for i, task in enumerate(todo[day], start=1):
                    print(f"{i}. {task}")
            else:
                print("No tasks yet.")

    elif option == "3":  # Delete Task
        day = choose_day()
        if day and todo[day]:
            for i, task in enumerate(todo[day], start=1):
                print(f"{i}. {task}")

            try:
                task_num = int(input("Enter task number to delete: "))
                if 1 <= task_num <= len(todo[day]):
                    removed = todo[day].pop(task_num - 1)
                    print(f"Removed: {removed}")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a number.")
        else:
            print("No tasks to delete.")

    elif option == "4":
        print("Goodbye 👋")
        break

    else:
        print("Invalid option.")