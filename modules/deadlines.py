from datetime import date
from database.db import get_connection


# ----------------------------------
# 1. ADD DEADLINE
# ----------------------------------

def add_deadline(title, description, due_date, priority):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO deadlines
        (title, description, due_date, priority, status)
        VALUES (?, ?, ?, ?, ?)
    """, (
        title,
        description,
        due_date,
        priority,
        "Pending"
    ))

    conn.commit()
    conn.close()


# ----------------------------------
# 2. GET ALL DEADLINES
# ----------------------------------

def get_deadlines():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM deadlines
        ORDER BY due_date ASC
    """)

    rows = cursor.fetchall()

    # Convert database rows into dictionaries.
    # This works whether SQLite returns tuples or Row objects.
    columns = [column[0] for column in cursor.description]

    deadlines = [
        dict(zip(columns, row))
        for row in rows
    ]

    conn.close()

    return deadlines


# ----------------------------------
# 3. UPDATE DEADLINE
# ----------------------------------

def update_deadline(
    deadline_id,
    title,
    description,
    due_date,
    priority,
    status
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE deadlines
        SET title = ?,
            description = ?,
            due_date = ?,
            priority = ?,
            status = ?
        WHERE deadline_id = ?
    """, (
        title,
        description,
        due_date,
        priority,
        status,
        deadline_id
    ))

    conn.commit()
    conn.close()


# ----------------------------------
# 4. DELETE DEADLINE
# ----------------------------------

def delete_deadline(deadline_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM deadlines
        WHERE deadline_id = ?
    """, (deadline_id,))

    conn.commit()
    conn.close()


# ----------------------------------
# 5. CALCULATE REMAINING DAYS
# ----------------------------------

def calculate_remaining_days(due_date):

    today = date.today()

    deadline_date = date.fromisoformat(due_date)

    remaining_days = (deadline_date - today).days

    return remaining_days


# ----------------------------------
# 6. GET DEADLINE STATUS
# ----------------------------------

def get_deadline_status(deadline):

    if deadline["status"] == "Completed":
        return "Completed"

    remaining_days = calculate_remaining_days(
        deadline["due_date"]
    )

    if remaining_days < 0:
        return "Overdue"

    return "Pending"
