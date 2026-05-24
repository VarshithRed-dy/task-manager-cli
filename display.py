RED = "\033[91m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
RESET = "\033[0m"


def color_text(text, color):
    return f"{color}{text}{RESET}"


def format_due_date(due_date):
    if due_date is None:
        return "-"
    return due_date


def color_priority(priority_text, priority):
    if priority == "high":
        return color_text(priority_text, RED)

    if priority == "medium":
        return color_text(priority_text, YELLOW)

    return priority_text


def color_status(status_text, status):
    if status == "completed":
        return color_text(status_text, GREEN)

    return status_text


def format_task_row(task):
    task_id, title, priority, due_date, status, created_at = task

    due_date = format_due_date(due_date)

    task_id_text = f"{task_id:<4}"
    title_text = f"{title:<25}"
    priority_text = f"{priority:<10}"
    due_date_text = f"{due_date:<12}"
    status_text = f"{status:<12}"
    created_at_text = f"{created_at:<20}"

    priority_text = color_priority(priority_text, priority)
    status_text = color_status(status_text, status)

    return f"{task_id_text} {title_text} {priority_text} {due_date_text} {status_text} {created_at_text}"


def display_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print(f"{'ID':<4} {'Title':<25} {'Priority':<10} {'Due Date':<12} {'Status':<12} {'Created At':<20}")
    print("-" * 90)

    for task in tasks:
        print(format_task_row(task))