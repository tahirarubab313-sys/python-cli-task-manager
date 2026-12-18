# Project Studio: CLI Task Manager

<p align="center"><img src="assets/banner.svg" alt="Project Studio: CLI Task Manager" width="100%"></p>

## 1. Project Overview

This project is a command-line **Task Manager** written in Python. It helps a user organise daily tasks by adding, viewing, searching, updating, deleting, filtering and counting them, and it includes a separate program that produces a **task progress report**.

The repository contains two independent programs:

| File | Purpose |
|---|---|
| `task_manager.py` | Interactive menu-based task manager (Program 1) |
| `task_summary_analyzer.py` | Task summary and progress analyzer (Program 2) |

```text
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
├── html/     (bonus: browser versions of the app)
│   ├── cli-task-manager.html
│   └── task-manager.html
└── assets/   (SVG images used in this README)
```

## 2. Description of Both Programs

### Program 1: `task_manager.py`

An interactive, menu-driven application. The menu is shown again after every action until the user selects **Exit**.

1. **Add a new task**: asks for a title and description (empty values are rejected), lets the user pick a category (`Study`, `Work`, `Personal`, `Health`), assigns a unique ID and sets the status to `Pending`.
2. **Display all tasks**: shows ID, title, description, category and status, or a message when there are no tasks.
3. **Search for a task**: search by task ID or by (part of) the title; shows the matching tasks or a "not found" message.
4. **Update task status**: changes a task to `Pending` or `Completed` after validating the ID and the status choice.
5. **Delete a task**: deletes by ID, prints a confirmation, and handles invalid or unavailable IDs.
6. **Display tasks by category**: shows only the tasks of the chosen category.
7. **Count tasks**: shows total, pending and completed counts.
8. **Exit**: ends the program. Invalid menu choices are handled without crashing.

<p align="center"><img src="assets/menu-flow.svg" alt="Program 1 flow diagram" width="100%"></p>

### Program 2: `task_summary_analyzer.py`

A standalone program that collects its own data (it does **not** use data from Program 1).

- Asks how many tasks to analyze (0 or more).
- For each task collects the title (cannot be empty), the category (`Study`, `Work`, `Personal`, `Health`) and the status (`Pending`, `Completed`). Input is case-insensitive (`work` becomes `Work`).
- Generates a report with: total tasks, completed count, pending count, tasks in each category, completion percentage, a list of pending tasks and a list of completed tasks.
- Handles zero tasks and invalid input without crashing.

<p align="center"><img src="assets/analyzer-flow.svg" alt="Program 2 flow diagram" width="100%"></p>

## 3. Python Concepts Used

| Concept | How it is used |
|---|---|
| Variables and data types | Strings (titles), integers (IDs, counts), floats (percentage), dictionaries (tasks), booleans |
| `input()` / `print()` | Menus, prompts and all program output |
| Conditionals (`if`, `elif`, `else`) | Menu dispatch, validation, "not found" checks |
| Loops (`for`, `while`) | `while True` menu and re-prompt loops; `for` loops to search, count and print tasks |
| Functions and parameters | One function per feature, e.g. `add_task()`, `find_task_by_id(task_id)`, `choose_option(label, options)` |
| Return values | `find_task_by_id()` returns a task or `None`; `read_task_count()` returns an int |
| Local and global scope | `tasks` and `next_id` are global (`global next_id` is used when adding); all other variables are local |
| String methods | `.strip()` removes extra spaces, `.title()` normalises category/status, `.lower()` for title search, `.isdigit()` for number checks |
| Lists and list operations | `.append()` adds a task, `.remove()` deletes one, `len()` counts them, list comprehensions filter them |
| Tuples | `CATEGORIES` and `STATUSES` hold the fixed options |
| Searching and filtering | Loops and comprehensions find tasks by ID/title/category/status |
| Validation and error handling | Empty-input checks, invalid ID/menu/category/status handling, `try/except` for `EOFError`/`KeyboardInterrupt` |
| f-strings | All formatted output, e.g. `f"Completion percentage: {percentage:.2f}%"` |

## 4. How to Run Both Programs

Requirements: Python 3.8 or later (no external libraries).

```bash
# Clone the repository
git clone https://github.com/tahirarubab313-sys/python-cli-task-manager.git
cd python-cli-task-manager

# Run Program 1
python task_manager.py

# Run Program 2 (separately)
python task_summary_analyzer.py
```

On some systems use `python3` instead of `python`.

## 5. Sample Input and Output

### Program 1: `task_manager.py`

Input used (typed in order): add a Study task, add a Personal task, search for "report", mark task 1 as Completed, count tasks, exit. Output (typed input shown after each prompt, menu repeated between actions):

```text
Welcome to the CLI Task Manager!

========== CLI TASK MANAGER ==========
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
======================================
Enter your choice (1-8): 1

--- Add a New Task ---
Enter task title: Submit report
Enter task description: Finish Python assignment
Select category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter category (1-4 or name): Study
Task added successfully! (Task ID: 1)

========== CLI TASK MANAGER ==========
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
======================================
Enter your choice (1-8): 1

--- Add a New Task ---
Enter task title: Revise OOP notes
Enter task description: Read chapter 5
Select category:
  1. Study
  2. Work
  3. Personal
  4. Health
Enter category (1-4 or name): Personal
Task added successfully! (Task ID: 2)

========== CLI TASK MANAGER ==========
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
======================================
Enter your choice (1-8): 2

--- All Tasks ---
----------------------------------------
Task ID     : 1
Title       : Submit report
Description : Finish Python assignment
Category    : Study
Status      : Pending
----------------------------------------
Task ID     : 2
Title       : Revise OOP notes
Description : Read chapter 5
Category    : Personal
Status      : Pending
----------------------------------------

========== CLI TASK MANAGER ==========
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
======================================
Enter your choice (1-8): 3

--- Search for a Task ---
Enter task ID or title to search: report
Found 1 matching task(s):
----------------------------------------
Task ID     : 1
Title       : Submit report
Description : Finish Python assignment
Category    : Study
Status      : Pending
----------------------------------------

========== CLI TASK MANAGER ==========
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
======================================
Enter your choice (1-8): 4

--- Update Task Status ---
Enter task ID: 1
Current status of task 1: Pending
Select status:
  1. Pending
  2. Completed
Enter status (1-2 or name): 2
Status of task 1 updated to Completed.

========== CLI TASK MANAGER ==========
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
======================================
Enter your choice (1-8): 7

--- Task Count ---
Total tasks     : 2
Pending tasks   : 1
Completed tasks : 1

========== CLI TASK MANAGER ==========
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
======================================
Enter your choice (1-8): 8
Thank you for using the CLI Task Manager. Goodbye!
```

### Program 2: `task_summary_analyzer.py`

```text
Welcome to the Task Summary and Progress Analyzer!
How many tasks do you want to analyze? 4

--- Task 1 ---
Task title: Read book
Task category (Study/Work/Personal/Health): Study
Task status (Pending/Completed): Pending

--- Task 2 ---
Task title: Fix login bug
Task category (Study/Work/Personal/Health): work
Task status (Pending/Completed): Completed

--- Task 3 ---
Task title: Go for a walk
Task category (Study/Work/Personal/Health): Health
Task status (Pending/Completed): Pending

--- Task 4 ---
Task title: Write report
Task category (Study/Work/Personal/Health): Work
Task status (Pending/Completed): Completed

========== TASK SUMMARY REPORT ==========
Total tasks: 4
Number of completed tasks: 2
Number of pending tasks: 2
Completion percentage: 50.00%

Tasks in each category:
  Study: 1
  Work: 2
  Personal: 0
  Health: 1

Pending Task List:
  1. Read book (Study)
  2. Go for a walk (Health)

Completed Task List:
  1. Fix login bug (Work)
  2. Write report (Work)
=========================================
```

## 6. Unit Cases & Test Cases with Test Results

All tests were executed by running each program with the given input and checking the output. **Result: 30 of 30 tests passed** (19 for Program 1, 11 for Program 2). The "Actual Result" column describes the behaviour observed during the test run.

<p align="center"><img src="assets/test-results.svg" alt="Test results" width="85%"></p>

### Program 1: `task_manager.py`

| ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| P1-01 | Add a valid task | Task added successfully! (Task ID: 1) | Task added; ID 1 assigned | Pass |
| P1-02 | Empty task title is rejected | Task title cannot be empty; Task added successfully | Error shown for empty title, then accepted a valid one | Pass |
| P1-03 | Empty task description is rejected | Task description cannot be empty; Task added successfully | Error shown for empty description, then accepted a valid one | Pass |
| P1-04 | Invalid category is rejected | Invalid category selection; Task added successfully | Errors for 9 and Hobby, then Personal accepted | Pass |
| P1-05 | View tasks when list is empty | No tasks available | Empty-list message displayed | Pass |
| P1-06 | Display all tasks (multiple) | Task ID     : 2; Title       : Task B | Both tasks displayed with all fields | Pass |
| P1-07 | Search existing task by ID | Found 1 matching task(s); Title       : Submit report | Task 1 details displayed | Pass |
| P1-08 | Search existing task by title | Found 1 matching task(s); Title       : Submit report | Task found by title | Pass |
| P1-09 | Search non-existing task | Task not found. No task matches '99'; Task not found. No task matches 'zebra' | 'Task not found' shown for both searches | Pass |
| P1-10 | Update task status to Completed | Status of task 1 updated to Completed; Status      : Completed | Status changed and shown as Completed | Pass |
| P1-11 | Update status with invalid ID / status | No task found with ID 99; Task ID must be a positive whole number; Invalid status selection; Status of task 1 updated to Pending | All invalid inputs rejected without crashing | Pass |
| P1-12 | Delete a task | Task 1 ('Submit report') deleted successfully; No tasks available | Confirmation shown; list now empty | Pass |
| P1-13 | Delete with invalid / unavailable ID | Task ID must be a positive whole number; No task found with ID 99 | Both invalid IDs handled | Pass |
| P1-14 | Display tasks by category | Tasks in the Study category; Title       : Read book | Only the Study task shown | Pass |
| P1-15 | Display category with no tasks | No tasks found in the Health category | No-task message for Health | Pass |
| P1-16 | Count tasks | Total tasks     : 3; Pending tasks   : 2; Completed tasks : 1 | Counts 3 / 2 / 1 | Pass |
| P1-17 | Unique task IDs | Task ID: 1); Task ID: 2); Task ID: 3) | IDs 1, 2, 3 never repeated | Pass |
| P1-18 | Invalid menu option | Invalid menu choice | Invalid choices rejected; menu shown again | Pass |
| P1-19 | Exit the application | Goodbye | Program exited normally | Pass |

### Program 2: `task_summary_analyzer.py`

| ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| P2-01 | Multiple valid tasks | Total tasks: 3; Number of completed tasks: 1; Number of pending tasks: 2; Completion percentage: 33.33% | Report totals correct | Pass |
| P2-02 | Zero tasks | No tasks to analyze | Zero-task message, no crash | Pass |
| P2-03 | Empty task title | Task title cannot be empty; Total tasks: 1 | Error shown, valid title then accepted | Pass |
| P2-04 | Invalid category | Invalid category; Study: 1 | Invalid values rejected; 'study' normalised to Study | Pass |
| P2-05 | Invalid status | Invalid status; Number of pending tasks: 1 | Invalid status rejected, Pending accepted | Pass |
| P2-06 | All completed (100%) | Completion percentage: 100.00%; Number of pending tasks: 0 | 100.00% and empty pending list | Pass |
| P2-07 | All pending (0%) | Completion percentage: 0.00%; Number of completed tasks: 0 | 0.00% and empty completed list | Pass |
| P2-08 | Mixture of completed and pending | Completion percentage: 50.00%; Study: 1; Work: 1; Personal: 1; Health: 1 | 50.00% and one task per category | Pass |
| P2-09 | Multiple tasks in same category | Study: 3; Work: 0 | Study count is 3 | Pass |
| P2-10 | Pending and completed lists | 1. Write essay (Study); 1. Deploy app (Work) | Both lists show correct titles | Pass |
| P2-11 | Invalid task count | Please enter a whole number (0 or more); Total tasks: 1 | Non-numeric and negative counts rejected | Pass |

## 7. HTML Edition (Bonus)

The same assignment is also available as browser apps. They are extra; the required submission is the two Python programs above.

| Version | File | Live demo (GitHub Pages) |
|---|---|---|
| Terminal-style CLI in the browser (type `python task_manager.py`) | [`html/cli-task-manager.html`](html/cli-task-manager.html) | https://tahirarubab313-sys.github.io/python-cli-task-manager/html/cli-task-manager.html |
| Visual interface with Task Manager, Summary Analyzer and self-tests | [`html/task-manager.html`](html/task-manager.html) | https://tahirarubab313-sys.github.io/python-cli-task-manager/html/task-manager.html |

The live demo links work once GitHub Pages is enabled for this repository (Settings, Pages, Source: Deploy from a branch, Branch: `main`, Folder: `/ (root)`). You can also download an HTML file and open it by double-clicking it.

## 8. Author Details

- **Name:** Tahira Rubab
- **GitHub Username:** tahirarubab313-sys
- **GitHub Repository URL:** https://github.com/tahirarubab313-sys/python-cli-task-manager
- **Email Address:** tahirarubab313@gmail.com
