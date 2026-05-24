# Entry point - CLI(Command Line Interface) argument parsing lives here.

import argparse

from db import create_table
from tasks import add_task, list_tasks, complete_task, delete_task, edit_task

def main():
    create_table()

    parser = argparse.ArgumentParser(description="Task Manager")

    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task")
    add_parser.add_argument("--priority", choices=["low", "medium", "high"], default="medium", help="Task priority")
    add_parser.add_argument("--due", help="Due date in YYYY-MM-DD format")

    list_parser = subparsers.add_parser("list", help="List all tasks or filter tasks by status or priority")
    list_parser.add_argument("--status", choices=["pending", "completed"], help="Status of tasks to list")
    list_parser.add_argument("--priority", choices=["low", "medium", "high"], help="Priority of tasks to list")

    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("id", help="ID of the task to mark completed")

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", help="ID of the task to be deleted")

    edit_parser = subparsers.add_parser("edit", help="Edit a task")
    edit_parser.add_argument("id", help="ID of the task to be edited")
    edit_parser.add_argument("--title", help="New title")
    edit_parser.add_argument("--priority", choices=["low", "medium", "high"], help="New priority")
    edit_parser.add_argument("--due", help="New due date in YYYY-MM-DD format")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.title, args.priority, args.due)
    elif args.command == "list":
        list_tasks(args.status, args.priority)
    elif args.command == "complete":
        complete_task(args.id)
    elif args.command == "delete":
        delete_task(args.id)
    elif args.command == "edit":
        edit_task(args.id, args.title, args.priority, args.due)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
    