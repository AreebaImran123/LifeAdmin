
import streamlit as st
from datetime import date
from database.db import get_connection


def show_my_tasks():

    st.title("My Tasks")
    st.write("Organize your activities and keep track of your progress.")

    # Fetch tasks from database
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM tasks
        ORDER BY due_date ASC
    """)

    tasks = cursor.fetchall()

    # -------------------------------
    # ADD NEW TASK
    # -------------------------------

    st.subheader("Add a New Task")

    with st.expander("➕ Add Task", expanded=False):

        with st.form("add_task_form"):

            title = st.text_input("Task Title")

            description = st.text_area("Description")

            priority = st.selectbox(
                "Priority",
                ["Low", "Medium", "High"]
            )

            due_date = st.date_input(
                "Due Date",
                value=date.today()
            )

            status = st.selectbox(
                "Task Status",
                ["Pending", "In Progress", "Completed"]
            )

            submit = st.form_submit_button("Save Task")

            if submit:

                if not title.strip():
                    st.error("Please enter a task title.")

                else:
                    cursor.execute("""
                        INSERT INTO tasks
                        (title, description, priority, due_date, status, completed_at)
                        VALUES (?, ?, ?, ?, ?,
                            CASE
                                WHEN ? = 'Completed' THEN CURRENT_TIMESTAMP
                                ELSE NULL
                            END
                        )
                    """, (
                        title.strip(),
                        description,
                        priority,
                        due_date.isoformat(),
                        status,
                        status
                    ))

                    conn.commit()

                    st.success("Task added successfully!")
                    st.rerun()

    # -------------------------------
    # DISPLAY TASKS
    # -------------------------------

    st.divider()
    st.subheader("Your Tasks")

    if not tasks:

        st.info("No tasks available. Add your first task!")

    else:

        for task in tasks:

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(f"### {task['title']}")

                    st.write(task["description"])

                    st.write(
                        f"**Priority:** {task['priority']}"
                    )

                    st.write(
                        f"**Due Date:** {task['due_date']}"
                    )

                    st.write(
                        f"**Status:** {task['status']}"
                    )

                with col2:

                    # DELETE TASK
                    if st.button(
                        "🗑️ Delete",
                        key=f"delete_{task['task_id']}"
                    ):

                        cursor.execute(
                            "DELETE FROM tasks WHERE task_id = ?",
                            (task["task_id"],)
                        )

                        conn.commit()
                        st.success("Task deleted!")
                        st.rerun()

    # -------------------------------
    # EDIT TASK
    # -------------------------------

    st.divider()
    st.subheader("Edit Existing Task")

    if tasks:

        task_options = {
            f"{task['title']} (ID: {task['task_id']})":
            task["task_id"]
            for task in tasks
        }

        selected_label = st.selectbox(
            "Select a task to edit",
            list(task_options.keys())
        )

        selected_id = task_options[selected_label]

        selected_task = next(
            task for task in tasks
            if task["task_id"] == selected_id
        )

        with st.form("edit_task_form"):

            new_title = st.text_input(
                "Task Title",
                value=selected_task["title"]
            )

            new_description = st.text_area(
                "Description",
                value=selected_task["description"] or ""
            )

            new_priority = st.selectbox(
                "Priority",
                ["Low", "Medium", "High"],
                index=["Low", "Medium", "High"].index(
                    selected_task["priority"]
                )
            )

            new_due_date = st.date_input(
                "Due Date",
                value=date.fromisoformat(
                    selected_task["due_date"]
                )
            )

            new_status = st.selectbox(
                "Task Status",
                ["Pending", "In Progress", "Completed"],
                index=[
                    "Pending",
                    "In Progress",
                    "Completed"
                ].index(selected_task["status"])
            )

            update = st.form_submit_button("Update Task")

            if update:

                if not new_title.strip():

                    st.error("Task title cannot be empty.")

                else:

                    cursor.execute("""
                    UPDATE tasks
                    SET title = ?,
                        description = ?,
                        priority = ?,
                        due_date = ?,
                        status = ?,
                        completed_at = CASE
                            WHEN ? = 'Completed' THEN CURRENT_TIMESTAMP
                            ELSE NULL
                        END
                    WHERE task_id = ?
                """, (
                    title,
                    description,
                    priority,
                    due_date,
                    status,
                    status,
                    selected_id
                ))

                    conn.commit()

                    st.success("Task updated successfully!")
                    st.rerun()

    conn.close()
