# To-Do List Manager

# create the empty list to store task
tasks = []

def show_menu():
    print("""
    ***** TO-DO LIST MENU *****
    1. Add Task
    2. View Tasks
    3. Mark Task as Complete
    4. Delete Task
    5. Exit
    """)
def add_task():
   
    task = input("Enter the task description: ")
    tasks.append({"task":task , "completed": False})
    print(f"Task, {'task'} added.")

def view_tasks():

    if not tasks:
        print("No tasks available.")
    else:
        for idx, task in enumerate(tasks, 1):
            status = "completed" if task["completed"] else "pending"
            print(f"{idx}. {task['task']} - {status}")

def mark_task_complete():

    try:
        task_num = int(input("Enter task number to mark as complete: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = True
            print(f"Task {task_num} marked as completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task():

    try:
        task_num = int(input("Enter task number to delete: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"Task '{removed_task['task']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    
     while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_task_complete()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Exited from the program")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()



