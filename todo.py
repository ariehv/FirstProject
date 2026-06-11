import json
import os

# The name of the file where our tasks will be saved permanently
DATA_FILE = "todo_data.json"

def load_tasks():
    """Loads tasks from the JSON file. Returns an empty list if the file doesn't exist."""
    # Check if the file exists on your Mac's drive
    if not os.path.exists(DATA_FILE):
        return []
    
    try:
        with open(DATA_FILE, "r") as file:
            # json.load() reads the file and converts it back into a Python list
            return json.load(file)
    except json.JSONDecodeError:
        # If the file gets corrupted or is completely blank, return an empty list
        return []

def save_tasks(tasks):
    """Saves the current list of tasks to the JSON file."""
    with open(DATA_FILE, "w") as file:
        # json.dump() takes our Python list and writes it safely as JSON text
        json.dump(tasks, file, indent=4)

def show_menu():
    """Prints the user menu options to the terminal."""
    print("\n--- TODO LIST MENU ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

def run_app():
    """Main loop that keeps the application running."""
    print("Welcome to your Persistent Python Todo App!")
    
    # Load any existing tasks from the disk right when the app starts
    todo_list = load_tasks()
    
    while True:
        show_menu()
        choice = input("\nChoose an option (1-4): ")
        
        if choice == "1":
            # View Tasks
            if not todo_list:
                print("\nYour todo list is currently empty!")
            else:
                print("\n--- YOUR TASKS ---")
                for index, task in enumerate(todo_list, start=1):
                    print(f"{index}. {task}")
                    
        elif choice == "2":
            # Add Task
            new_task = input("Enter the task description: ")
            if new_task.strip() == "":
                print("Task cannot be empty!")
            else:
                todo_list.append(new_task)
                save_tasks(todo_list)  # Save to disk immediately after adding
                print(f"'{new_task}' has been added and saved.")
                
        elif choice == "3":
            # Delete Task
            if not todo_list:
                print("No tasks to delete.")
            else:
                try:
                    print("\n--- CURRENT TASKS ---")
                    for index, task in enumerate(todo_list, start=1):
                        print(f"{index}. {task}")
                        
                    task_num = int(input("Enter the number of the task to delete: "))
                    deleted_task = todo_list.pop(task_num - 1)
                    save_tasks(todo_list)  # Save to disk immediately after deleting
                    print(f"'{deleted_task}' has been removed from disk.")
                except (ValueError, IndexError):
                    print("Invalid task number. Please try again.")
                    
        elif choice == "4":
            # Exit
            print("Goodbye! Your tasks are safe.")
            break
            
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    run_app()
