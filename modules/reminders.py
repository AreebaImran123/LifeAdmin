
from datetime import date, timedelta
from database.db import get_connection


def get_reminders(days_ahead=7):

    today = date.today()
    end_date = today + timedelta(days=days_ahead)

    conn = get_connection()
    cursor = conn.cursor()

    reminders = []

    # ----------------------------------
    # 1. GET UPCOMING TASKS
    # ----------------------------------

    cursor.execute("""
        SELECT task_id, title, description,
               due_date, priority, status
        FROM tasks
        WHERE status != 'Completed'
    """)

    tasks = cursor.fetchall()

    for task in tasks:

        due_date = date.fromisoformat(task["due_date"])

        if due_date <= end_date:

            remaining_days = (due_date - today).days

            if remaining_days < 0:
                reminder_status = "Overdue"

            elif remaining_days == 0:
                reminder_status = "Due Today"

            else:
                reminder_status = "Upcoming"

            reminders.append({
                "id": task["task_id"],
                "title": task["title"],
                "description": task["description"],
                "date": task["due_date"],
                "time": None,
                "priority": task["priority"],
                "category": "Task",
                "status": reminder_status,
                "days_remaining": remaining_days
            })

    # ----------------------------------
    # 2. GET UPCOMING APPOINTMENTS
    # ----------------------------------

    cursor.execute("""
        SELECT appointment_id, title, description,
               appointment_date, appointment_time,
               location, status
        FROM appointments
        WHERE status = 'Scheduled'
    """)

    appointments = cursor.fetchall()

    for appointment in appointments:

        appointment_date = date.fromisoformat(
            appointment["appointment_date"]
        )

        if today <= appointment_date <= end_date:

            remaining_days = (
                appointment_date - today
            ).days

            if remaining_days == 0:
                reminder_status = "Due Today"
            else:
                reminder_status = "Upcoming"

            reminders.append({
                "id": appointment["appointment_id"],
                "title": appointment["title"],
                "description": appointment["description"],
                "date": appointment["appointment_date"],
                "time": appointment["appointment_time"],
                "priority": None,
                "category": "Appointment",
                "status": reminder_status,
                "days_remaining": remaining_days,
                "location": appointment["location"]
            })

    # ----------------------------------
    # 3. GET UPCOMING DEADLINES
    # ----------------------------------

    cursor.execute("""
        SELECT deadline_id, title, description,
               due_date, priority, status
        FROM deadlines
        WHERE status != 'Completed'
    """)

    deadlines = cursor.fetchall()

    for deadline in deadlines:

        due_date = date.fromisoformat(
            deadline["due_date"]
        )

        if due_date <= end_date:

            remaining_days = (due_date - today).days

            if remaining_days < 0:
                reminder_status = "Overdue"

            elif remaining_days == 0:
                reminder_status = "Due Today"

            else:
                reminder_status = "Upcoming"

            reminders.append({
                "id": deadline["deadline_id"],
                "title": deadline["title"],
                "description": deadline["description"],
                "date": deadline["due_date"],
                "time": None,
                "priority": deadline["priority"],
                "category": "Deadline",
                "status": reminder_status,
                "days_remaining": remaining_days
            })

    conn.close()

    # ----------------------------------
    # 4. SORT REMINDERS BY DATE
    # ----------------------------------

    reminders.sort(
        key=lambda reminder: (
            reminder["date"],
            reminder["time"] or ""
        )
    )

    return reminders
