import streamlit as st
from datetime import date

from modules.deadlines import (
    add_deadline,
    get_deadlines,
    update_deadline,
    delete_deadline,
    calculate_remaining_days,
    get_deadline_status
)


def show_deadlines():

    st.title("Deadlines")

    st.write(
        "Track your important deadlines and never miss a due date."
    )

    st.divider()

    # ----------------------------------
    # ADD NEW DEADLINE
    # ----------------------------------

    st.subheader("Add New Deadline")

    with st.expander("➕ Add Deadline", expanded=False):

        with st.form("add_deadline_form"):

            title = st.text_input("Deadline Title")

            description = st.text_area("Description")

            due_date = st.date_input(
                "Due Date",
                value=date.today()
            )

            priority = st.selectbox(
                "Priority",
                ["Low", "Medium", "High"]
            )

            submit = st.form_submit_button("Save Deadline")

            if submit:

                if not title.strip():

                    st.error("Please enter a deadline title.")

                else:

                    add_deadline(
                        title.strip(),
                        description,
                        due_date.isoformat(),
                        priority
                    )

                    st.success("Deadline added successfully!")

                    st.rerun()

    st.divider()

    # ----------------------------------
    # DISPLAY DEADLINES
    # ----------------------------------

    st.subheader("All Deadlines")

    deadlines = get_deadlines()

    if not deadlines:

        st.info("No deadlines available. Add your first deadline!")

    else:

        for deadline in deadlines:

            remaining_days = calculate_remaining_days(
                deadline["due_date"]
            )

            status = get_deadline_status(deadline)

            if status == "Completed":

                remaining_text = "Completed"

            elif remaining_days < 0:

                remaining_text = (
                    f"{abs(remaining_days)} days overdue"
                )

            elif remaining_days == 0:

                remaining_text = "Due today"

            elif remaining_days == 1:

                remaining_text = "1 day remaining"

            else:

                remaining_text = (
                    f"{remaining_days} days remaining"
                )

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(
                        f"### {deadline['title']}"
                    )

                    st.write(
                        deadline["description"] or "No description"
                    )

                    st.write(
                        f"📅 Due Date: {deadline['due_date']}"
                    )

                    st.write(
                        f"⭐ Priority: {deadline['priority']}"
                    )

                    st.write(
                        f"⏳ Remaining: {remaining_text}"
                    )

                    st.write(
                        f"Status: {status}"
                    )

                with col2:

                    if st.button(
                        "🗑️ Delete",
                        key=f"delete_deadline_{deadline['deadline_id']}"
                    ):

                        delete_deadline(
                            deadline["deadline_id"]
                        )

                        st.success("Deadline deleted!")

                        st.rerun()

    st.divider()

    # ----------------------------------
    # EDIT DEADLINE
    # ----------------------------------

    st.subheader("Edit Deadline")

    deadlines = get_deadlines()

    if deadlines:

        deadline_options = {
            f"{d['title']} (ID: {d['deadline_id']})":
            d["deadline_id"]
            for d in deadlines
        }

        selected = st.selectbox(
            "Select Deadline",
            list(deadline_options.keys())
        )

        selected_id = deadline_options[selected]

        selected_deadline = next(
            d for d in deadlines
            if d["deadline_id"] == selected_id
        )

        with st.form("edit_deadline_form"):

            new_title = st.text_input(
                "Deadline Title",
                value=selected_deadline["title"]
            )

            new_description = st.text_area(
                "Description",
                value=selected_deadline["description"] or ""
            )

            new_due_date = st.date_input(
                "Due Date",
                value=date.fromisoformat(
                    selected_deadline["due_date"]
                )
            )

            new_priority = st.selectbox(
                "Priority",
                ["Low", "Medium", "High"],
                index=[
                    "Low", "Medium", "High"
                ].index(selected_deadline["priority"])
            )

            new_status = st.selectbox(
                "Status",
                ["Pending", "Completed"],
                index=[
                    "Pending", "Completed"
                ].index(selected_deadline["status"])
            )

            update = st.form_submit_button("Update Deadline")

            if update:

                if not new_title.strip():

                    st.error("Deadline title cannot be empty.")

                else:

                    update_deadline(
                        selected_id,
                        new_title.strip(),
                        new_description,
                        new_due_date.isoformat(),
                        new_priority,
                        new_status
                    )

                    st.success("Deadline updated successfully!")

                    st.rerun()

    else:

        st.info("There are no deadlines available to edit.")
