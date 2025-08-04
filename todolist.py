todo_list = []
def show_tasks():
    if not todo_list:
        print("\nYour to-do list is empty.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(todo_list, start=1):
            print(f"{i}. {task}")
def add_task():
    task = input("\nEnter the task to add: ").strip()
    if task:
        todo_list.append(task)
        print("Task added successfully.")
    else:
        print("Task cannot be empty.")
def update_task():
    show_tasks()
    try:
        index = int(input("\nEnter the task number to update: ")) - 1
        if 0 <= index < len(todo_list):
            new_task = input("Enter the new task: ").strip()
            if new_task:
                todo_list[index] = new_task
                print("Task updated successfully.")
            else:
                print("New task cannot be empty.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
def delete_task():
    show_tasks()
    try:
        index = int(input("\nEnter the task number to delete: ")) - 1
        if 0 <= index < len(todo_list):
            removed = todo_list.pop(index)
            print(f"Task '{removed}' deleted successfully.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
def main():
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option (1-5): ")
        if choice == '1':
            show_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            update_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("\nThank you for using the To-Do List App.Goodbye!")
            break
        else:
            print("Invalid choice.Please select a number from 1 to 5.")
if __name__ == "__main__":
    main()
