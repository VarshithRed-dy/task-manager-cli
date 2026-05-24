# All database logic - connection, table creation lives here.

import sqlite3

def get_connection():
    connection = sqlite3.connect("tasks.db")
    return connection

def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            priority TEXT DEFAULT "medium",
            due_date TEXT,
            status TEXT DEFAULT "pending",
            created_at TEXT
        )
    """)

    connection.commit();
    connection.close();

if __name__ == "__main__":
    create_table()
    print("Database and table are created sucessfully.")
