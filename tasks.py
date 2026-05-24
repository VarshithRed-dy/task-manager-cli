# All task operations - add, list, delete, update, filter

from datetime import datetime
from db import get_connection
from display import display_tasks


VALID_PRIORITIES = ["low", "medium", "high"]


def is_valid_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def add_task(title, priority = "medium", due_date = None):
    if not title or title.strip() == "":
        print("Error: Title cannot be empty.")
        return
    if priority not in VALID_PRIORITIES:
        print(f"Error: priorities must be in {VALID_PRIORITIES}.")
        return
    if due_date and not is_valid_date(due_date):
        print("Error: due date must be in YYYY-MM-DD format.")
        return
    
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute("""
            INSERT INTO tasks (title, priority, due_date, created_at)
            VALUES (?, ?, ?, ?)
        """, (title, priority, due_date, created_at))

        connection.commit()
        print(f"Task added successfully.")
    except Exception as error:
        print(f"Database error: {error}")
    finally:
        if connection:
            connection.close()


def list_tasks(status=None, priority=None):
    connection = None
    tasks = []

    try:
        connection = get_connection()
        cursor = connection.cursor()

        #fetch all tasks from database in increasing order of id.
        query = """SELECT * FROM tasks """

        conditions = []
        values = []

        if status:
            conditions.append(" status = ? ")
            values.append(status)
        
        if priority:
            conditions.append(" priority = ? ")
            values.append(priority)

        if conditions:
            query += " WHERE "+ " AND ".join(conditions)

        query +=" ORDER BY id"

        cursor.execute(query, values)

        tasks = cursor.fetchall()
        display_tasks(tasks)
    except Exception as error:
        print(f"Database error: {error}")
    finally:
        if connection:
            connection.close()

def complete_task(task_id):
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE tasks
            SET status = ?
            WHERE id = ?
        """, ("completed", task_id))

        connection.commit()

        if cursor.rowcount == 0:
            print(f"Error: No task found with ID {task_id}.")
        else:
            print(f"Task {task_id} marked as complete.")
    except Exception as error:
        print(f"Database error: {error}")
    finally:
        if connection:
            connection.close()

def delete_task(task_id):
    confirmation = input(f"Are you sure you want to delete task {task_id}? (y/n): ")

    if conformation.lower() != "y":
        print("Delete cancelled.")
        return

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM tasks
            WHERE id = ?
        """, (task_id, ))

        connection.commit()

        if cursor.rowcount == 0:
            print(f"Error: No task found with id {task_id}")
        else:
            print(f"Task {task_id} deleted successfully.")
    except Exception as error:
        print(f"Database error: {error}")
    finally:
        if connection:
            connection.close()

def edit_task(task_id, title=None, priority=None, due_date = None):
    updates = []
    values = []

    if title is not None:
        if title.strip() == "":
            print("Error: Title cannot be empty.")
            return

        updates.append(" title = ? ")
        values.append(title)

    if priority is not None:
        if priority not in VALID_PRIORITIES:
            print(f"Error: priorities must be in {VALID_PRIORITIES}.")
            return
        
        updates.append(" priority = ? ")
        values.append(priority)

    if due_date is not None:
        if not is_valid_date(due_date):
            print("Error: date should be in  YYYY-MM-DD format.")
            return

        updates.append(" due_date = ? ")
        values.append(due_date)

    if not updates:
        print("Error: Please provide at least one field to update.")
        return

    values.append(task_id)

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        query = "UPDATE tasks SET "+ ", ".join(updates)+" WHERE id = ?"

        cursor.execute(query, values)

        connection.commit()

        if cursor.rowcount == 0:
            print(f"No task found with id {task_id}.")
        else:
            print(f"Task {task_id} updated successfully.")
    except Exception as error:
        print(f"Database error: {error}")
    finally:
        if connection:
            connection.close()

