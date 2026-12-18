"""
Project Studio: CLI Task Manager (Program 1)

A menu-based command-line application to add, view, search, update,
delete, filter and count daily tasks. Tasks are kept in memory while
the program is running.
"""

# Fixed options are stored in tuples because they never change.
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")

# Global data shared by all functions.
tasks = []    # list of task dictionaries
next_id = 1   # counter used to give every task a unique ID


def get_non_empty_input(prompt, field_name):
    """Keep asking until the user types something that is not empty."""
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print(f"Error: {field_name} cannot be empty. Please try again.")


def choose_option(label, options):
    """Show a numbered list of options and return the chosen one.

    The user may type the option number or the option name.
    """
    while True:
        print(f"Select {label}:")
        for number, option in enumerate(options, start=1):
            print(f"  {number}. {option}")
        choice = input(f"Enter {label} (1-{len(options)} or name): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        if choice.title() in options:
            return choice.title()
        print(f"Error: Invalid {label} selection. Please try again.")


def read_task_id():
    """Ask for a task ID. Return it as an int, or None if the input is invalid."""
    raw = input("Enter task ID: ").strip()
    if not raw.isdigit():
        print("Error: Task ID must be a positive whole number.")
        return None
    return int(raw)


def find_task_by_id(task_id):
    """Return the task dictionary with the given ID, or None if not found."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def print_task(task):
    """Print the details of a single task."""
    print("-" * 40)
    print(f"Task ID     : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Category    : {task['category']}")
    print(f"Status      : {task['status']}")


def add_task():
    """Feature 1: add a new task."""
    global next_id
    print("\n--- Add a New Task ---")
    title = get_non_empty_input("Enter task title: ", "Task title")
    description = get_non_empty_input("Enter task description: ", "Task description")
    category = choose_option("category", CATEGORIES)

    task = {
        "id": next_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    next_id += 1
    print(f"Task added successfully! (Task ID: {task['id']})")


def display_all_tasks():
    """Feature 2: display every task."""
    print("\n--- All Tasks ---")
    if len(tasks) == 0:
        print("No tasks available. Add a task first.")
        return
    for task in tasks:
        print_task(task)
    print("-" * 40)


def search_task():
    """Feature 3: search by task ID or by (part of) the title."""
    print("\n--- Search for a Task ---")
    query = input("Enter task ID or title to search: ").strip()
    if query == "":
        print("Error: Search text cannot be empty.")
        return

    matches = []
    for task in tasks:
        id_match = query.isdigit() and task["id"] == int(query)
        title_match = query.lower() in task["title"].lower()
        if id_match or title_match:
            matches.append(task)

    if len(matches) == 0:
        print(f"Task not found. No task matches '{query}'.")
        return
    print(f"Found {len(matches)} matching task(s):")
    for task in matches:
        print_task(task)
    print("-" * 40)


def update_task_status():
    """Feature 4: change a task's status to Pending or Completed."""
    print("\n--- Update Task Status ---")
    task_id = read_task_id()
    if task_id is None:
        return
    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return
    print(f"Current status of task {task_id}: {task['status']}")
    new_status = choose_option("status", STATUSES)
    task["status"] = new_status
    print(f"Status of task {task_id} updated to {new_status}.")


def delete_task():
    """Feature 5: delete a task by ID."""
    print("\n--- Delete a Task ---")
    task_id = read_task_id()
    if task_id is None:
        return
    task = find_task_by_id(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return
    tasks.remove(task)
    print(f"Task {task_id} ('{task['title']}') deleted successfully.")


def display_tasks_by_category():
    """Feature 6: show only the tasks of one category."""
    print("\n--- Tasks by Category ---")
    category = choose_option("category", CATEGORIES)
    found = [task for task in tasks if task["category"] == category]
    if len(found) == 0:
        print(f"No tasks found in the {category} category.")
        return
    print(f"Tasks in the {category} category:")
    for task in found:
        print_task(task)
    print("-" * 40)


def count_tasks():
    """Feature 7: show total, pending and completed counts."""
    pending = 0
    completed = 0
    for task in tasks:
        if task["status"] == "Pending":
            pending += 1
        else:
            completed += 1
    print("\n--- Task Count ---")
    print(f"Total tasks     : {len(tasks)}")
    print(f"Pending tasks   : {pending}")
    print(f"Completed tasks : {completed}")


def show_menu():
    """Print the main menu."""
    print("\n========== CLI TASK MANAGER ==========")
    print("1. Add a new task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Update task status")
    print("5. Delete a task")
    print("6. Display tasks by category")
    print("7. Count tasks")
    print("8. Exit")
    print("======================================")


def main():
    """Run the menu loop until the user chooses Exit."""
    print("Welcome to the CLI Task Manager!")
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            display_all_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_task_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            display_tasks_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            print("Thank you for using the CLI Task Manager. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")
