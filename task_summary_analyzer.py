"""
Project Studio: Task Summary and Progress Analyzer (Program 2)

Collects task information from the user and prints a summary report.
This program works independently of task_manager.py.
"""

# Fixed options are stored in tuples because they never change.
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def read_task_count():
    """Ask how many tasks to analyze. Accepts 0 or any positive whole number."""
    while True:
        raw = input("How many tasks do you want to analyze? ").strip()
        if raw.isdigit():
            return int(raw)
        print("Error: Please enter a whole number (0 or more).")


def get_non_empty_input(prompt, field_name):
    """Keep asking until the user types something that is not empty."""
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print(f"Error: {field_name} cannot be empty. Please try again.")


def get_valid_choice(prompt, options, label):
    """Keep asking until the user types one of the allowed options."""
    while True:
        value = input(prompt).strip().title()
        if value in options:
            return value
        print(f"Error: Invalid {label}. Choose from: {', '.join(options)}.")


def collect_task(number):
    """Collect title, category and status for one task and return it as a dictionary."""
    print(f"\n--- Task {number} ---")
    title = get_non_empty_input("Task title: ", "Task title")
    category = get_valid_choice(
        f"Task category ({'/'.join(CATEGORIES)}): ", CATEGORIES, "category")
    status = get_valid_choice(
        f"Task status ({'/'.join(STATUSES)}): ", STATUSES, "status")
    return {"title": title, "category": category, "status": status}


def calculate_completion_percentage(completed, total):
    """Return the completion percentage (0 when there are no tasks)."""
    if total == 0:
        return 0.0
    return completed / total * 100


def generate_report(tasks):
    """Print the full summary report for a list of task dictionaries."""
    total = len(tasks)
    print("\n========== TASK SUMMARY REPORT ==========")
    if total == 0:
        print("No tasks to analyze.")
        return

    pending_tasks = [task for task in tasks if task["status"] == "Pending"]
    completed_tasks = [task for task in tasks if task["status"] == "Completed"]
    percentage = calculate_completion_percentage(len(completed_tasks), total)

    print(f"Total tasks: {total}")
    print(f"Number of completed tasks: {len(completed_tasks)}")
    print(f"Number of pending tasks: {len(pending_tasks)}")
    print(f"Completion percentage: {percentage:.2f}%")

    print("\nTasks in each category:")
    for category in CATEGORIES:
        count = 0
        for task in tasks:
            if task["category"] == category:
                count += 1
        print(f"  {category}: {count}")

    print("\nPending Task List:")
    if len(pending_tasks) == 0:
        print("  (none)")
    for index, task in enumerate(pending_tasks, start=1):
        print(f"  {index}. {task['title']} ({task['category']})")

    print("\nCompleted Task List:")
    if len(completed_tasks) == 0:
        print("  (none)")
    for index, task in enumerate(completed_tasks, start=1):
        print(f"  {index}. {task['title']} ({task['category']})")
    print("=========================================")


def main():
    """Collect the tasks, then generate the report."""
    print("Welcome to the Task Summary and Progress Analyzer!")
    count = read_task_count()
    tasks = []
    for number in range(1, count + 1):
        tasks.append(collect_task(number))
    generate_report(tasks)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")
