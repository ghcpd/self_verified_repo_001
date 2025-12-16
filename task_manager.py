"""
Simple command-line task manager application
"""

tasks = []

def add_task(task_name):
    """Add a new task"""
    tasks.append({"id": len(tasks), "name": task_name, "completed": False})
    print(f"✓ Task added: {task_name}")

def list_tasks():
    """List all tasks"""
    if not tasks:
        print("No tasks yet")
        return
    
    print("\nCurrent task list:")
    print("-" * 50)
    for task in tasks:
        status = "✓" if task["completed"] else "○"
        print(f"{task['id']}. [{status}] {task['name']}")
    print("-" * 50)

def delete_task(task_id):
    """Delete a task by ID"""
    del tasks[task_id]
    print(f"✓ Task {task_id} deleted")

def complete_task(task_id):
    """Mark a task as completed"""
    if 0 <= task_id < len(tasks):
        tasks[task_id]["completed"] = True
        print(f"✓ Task {task_id} completed")
    else:
        print("Error: Task ID does not exist")

def main():
    """Main program"""
    print("=" * 50)
    print("      Welcome to Simple Task Manager")
    print("=" * 50)
    
    while True:
        print("\nPlease choose an option:")
        print("1. Add task")
        print("2. View task list")
        print("3. Delete task")
        print("4. Complete task")
        print("5. Exit")
        
        choice = input("\nEnter option (1-5): ").strip()
        
        if choice == "1":
            task_name = input("Enter task name: ").strip()
            if task_name:
                add_task(task_name)
            else:
                print("Task name cannot be empty")
        
        elif choice == "2":
            list_tasks()
        
        elif choice == "3":
            list_tasks()
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task(task_id)
            except ValueError:
                print("Error: Please enter a valid number")
            except IndexError:
                print("Error: Task ID does not exist")
        
        elif choice == "4":
            list_tasks()
            try:
                task_id = int(input("Enter task ID to complete: "))
                complete_task(task_id)
            except ValueError:
                print("Error: Please enter a valid number")
        
        elif choice == "5":
            print("\nThank you for using Task Manager. Goodbye!")
            break
        
        else:
            print("Invalid option, please try again")

if __name__ == "__main__":
    main()
