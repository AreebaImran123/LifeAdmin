import streamlit as st
import sqlite3

from datetime import date, datetime
from database.db import get_connection


def show_dashboard():
    # 1. Welcome message
    current_hour = datetime.now().hour

    if current_hour < 12:
        greeting = "Good Morning"
    elif current_hour < 17:
        greeting = "Good Afternoon"
    elif current_hour < 20:
        greeting = "Good Evening"
    else:
        greeting = "Good Night"

    st.title(f"{greeting}! 👋")
    st.write("Welcome to your LifeAdmin Dashboard.")

    st.info(
            f"Today's Date: {date.today().strftime('%d %B %Y')}"
        )

    # 2. Task statistics
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM tasks
        WHERE status = 'Completed'
    """)
    completed_tasks = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM tasks
        WHERE status IN ('Pending', 'In Progress')
    """)
    pending_tasks = cursor.fetchone()[0]

    conn.close()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tasks", total_tasks)
    col2.metric("Completed Tasks", completed_tasks)
    col3.metric("Pending Tasks", pending_tasks)

    # 3. Upcoming appointments
    st.subheader("Upcoming Appointments")

    conn = get_connection()
    cursor = conn.cursor()

    today = date.today().isoformat()

    cursor.execute("""
        SELECT title, appointment_date, appointment_time
        FROM appointments
        WHERE appointment_date >= ?
        AND status = 'Scheduled'
        ORDER BY appointment_date ASC, appointment_time ASC
        LIMIT 5
    """, (today,))

    appointments = cursor.fetchall()
    conn.close()

    if appointments:
        for appointment in appointments:
            st.write(
                f"📅 **{appointment['title']}**"
                f" — {appointment['appointment_date']}"
                f" at {appointment['appointment_time']}"
            )
    else:
        st.info("No upcoming appointments.")

    # 4. Upcoming deadlines
    st.subheader("Upcoming Deadlines")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT title, due_date, priority
        FROM deadlines
        WHERE due_date >= ?
        AND status = 'Pending'
        ORDER BY due_date ASC
        LIMIT 5
    """, (today,))

    deadlines = cursor.fetchall()
    conn.close()

    if deadlines:
        for deadline in deadlines:
            st.write(
                f"📌 **{deadline['title']}**"
                f" — Due: {deadline['due_date']}"
                f" | Priority: {deadline['priority']}"
            )
    else:
        st.info("No upcoming deadlines.")


    # 5. Quick Add Task   
    st.subheader("Quick Add Task")

    with st.form("quick_add_task"):

        task_title = st.text_input("Task Title")

        priority = st.selectbox(
            "Priority",
            ["High", "Medium", "Low"]
        )

        due_date = st.date_input(
            "Due Date",
            value=date.today()
        )

        submit = st.form_submit_button("Add Task")

        if submit:

            if task_title.strip() == "":
                st.warning("Please enter a task title.")

            else:
                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO tasks
                    (title, priority, due_date)
                    VALUES (?, ?, ?)
                """, (
                    task_title.strip(),
                    priority,
                    due_date.isoformat()
                ))

                conn.commit()
                conn.close()

                st.success("Task added successfully!")
                st.rerun()