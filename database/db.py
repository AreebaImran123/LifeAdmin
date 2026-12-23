import sqlite3
from pathlib import Path

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database file path
DB_PATH = BASE_DIR / "lifeadmin.db"


def get_connection():
    """Create and return a database connection."""

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    return conn


def initialize_database():
    """Create database tables if they do not exist."""

    conn = get_connection()
    cursor = conn.cursor()

    # 1. Tasks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            task_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT NOT NULL DEFAULT 'Medium',
            due_date TEXT,
            status TEXT NOT NULL DEFAULT 'Pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 2. Appointments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            appointment_date TEXT NOT NULL,
            appointment_time TEXT NOT NULL,
            location TEXT,
            status TEXT DEFAULT 'Scheduled',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 3. Deadlines table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS deadlines (
            deadline_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT NOT NULL,
            priority TEXT DEFAULT 'Medium',
            status TEXT DEFAULT 'Pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Add completed_at column if it does not already exist
    cursor.execute("""
        PRAGMA table_info(tasks)
    """)

    columns = [column["name"] for column in cursor.fetchall()]

    if "completed_at" not in columns:
        cursor.execute("""
            ALTER TABLE tasks
            ADD COLUMN completed_at TEXT
        """)
        

    conn.commit()
    conn.close()

