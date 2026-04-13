import json


FILENAME = "tasks.json"

task =[]

def show_menu():
    print("\n --- Task Manager ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")
    
    
def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        json.dump(tasks, f)
        
def load_tasks():
    try:
        with open(FILENAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def view_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
    else:
        print("\nTasks:")
        for i , task in enumerate(tasks):
            status = " ✓ Done" if task["done"] else "○ Not Done"
            print(f"{i + 1}. [{status}] {task['name']}")
            
            
def add_task(tasks):
    name= input ("Enter task name: ")
    if name:
        tasks.append({"name": name, "done": False})
        print(f"Added : {name}")
    else:
        print("Task name cannot be empty.")
        
def delete_task(tasks):
    view_tasks(tasks)
    try:
        num = int(input(" Delete task number: ")) -1
        removed= tasks.pop(num)
        print(f"Deleted: {removed['name']}")
    except (ValueError, IndexError):
        print("Invalid task number.")
        
def complete_task(tasks):
    view_tasks(tasks)
    try:
        num= int(input("Complete task number: ")) -1
        tasks[num]["done"] = True
        print(f"Completed: {tasks[num]['name']}")
    except (ValueError, IndexError):
        print("Invalid task number.")
    

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")
        
        if choice == '1':
            view_tasks(task)
        elif choice == '2':
            add_task(task)
        elif choice == '3':
            complete_task(task)
        elif choice == '4':
            delete_task(task)
        elif choice == '5':
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
    