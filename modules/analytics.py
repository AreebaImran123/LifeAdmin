
from datetime import date, timedelta

from database.db import get_connection


def get_task_summary():
    """Return overall task statistics."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS total_tasks,
            SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END)
                AS completed_tasks,
            SUM(CASE WHEN status != 'Completed' THEN 1 ELSE 0 END)
                AS pending_tasks
        FROM tasks
    """)

    result = cursor.fetchone()
    conn.close()

    total = result["total_tasks"] or 0
    completed = result["completed_tasks"] or 0
    pending = result["pending_tasks"] or 0

    percentage = (completed / total * 100) if total > 0 else 0

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "completion_percentage": round(percentage, 1)
    }


def get_weekly_productivity():
    """Count tasks completed on each of the last seven days."""

    today = date.today()
    start_date = today - timedelta(days=6)

    # Create all seven dates, including days with zero completions.
    daily_counts = {
        (start_date + timedelta(days=i)).isoformat(): 0
        for i in range(7)
    }

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DATE(completed_at) AS completion_date,
               COUNT(*) AS total
        FROM tasks
        WHERE status = 'Completed'
          AND completed_at IS NOT NULL
          AND DATE(completed_at) BETWEEN ? AND ?
        GROUP BY DATE(completed_at)
    """, (start_date.isoformat(), today.isoformat()))

    for row in cursor.fetchall():
        daily_counts[row["completion_date"]] = row["total"]

    conn.close()

    return [
        {"Date": day, "Completed Tasks": count}
        for day, count in daily_counts.items()
    ]


def get_priority_distribution():
    """Count tasks by priority."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT priority, COUNT(*) AS total
        FROM tasks
        GROUP BY priority
    """)

    results = cursor.fetchall()
    conn.close()

    distribution = {
        "High": 0,
        "Medium": 0,
        "Low": 0
    }

    for row in results:
        if row["priority"] in distribution:
            distribution[row["priority"]] = row["total"]

    return [
        {"Priority": priority, "Tasks": count}
        for priority, count in distribution.items()
    ]
