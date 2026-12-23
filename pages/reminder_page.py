import streamlit as st

from modules.reminders import get_reminders



def show_reminders():

    st.title("Reminders")

    st.write(
        "Stay updated with your upcoming tasks, appointments and deadlines."
    )

    st.divider()

    # ----------------------------------
    # GET REMINDERS
    # ----------------------------------

    reminders = get_reminders(days_ahead=7)

    # ----------------------------------
    # SUMMARY COUNTS
    # ----------------------------------

    overdue_count = sum(
        1 for r in reminders
        if r["status"] == "Overdue"
    )

    today_count = sum(
        1 for r in reminders
        if r["status"] == "Due Today"
    )

    upcoming_count = sum(
        1 for r in reminders
        if r["status"] == "Upcoming"
    )

    # ----------------------------------
    # DISPLAY SUMMARY
    # ----------------------------------

    st.subheader("Reminder Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Overdue",
        overdue_count
    )

    col2.metric(
        "Due Today",
        today_count
    )

    col3.metric(
        "Upcoming",
        upcoming_count
    )

    st.divider()

    # ----------------------------------
    # FILTER REMINDERS
    # ----------------------------------

    st.subheader("Your Reminders")

    selected_category = st.selectbox(
        "Filter by Category",
        [
            "All",
            "Task",
            "Appointment",
            "Deadline"
        ]
    )

    if selected_category != "All":

        filtered_reminders = [
            r for r in reminders
            if r["category"] == selected_category
        ]

    else:

        filtered_reminders = reminders

    # ----------------------------------
    # DISPLAY REMINDER CARDS
    # ----------------------------------

    if not filtered_reminders:

        st.info("No reminders available.")

    else:

        for reminder in filtered_reminders:

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(
                        f"### {reminder['title']}"
                    )

                    st.caption(
                        f"Category: {reminder['category']}"
                    )

                    if reminder["description"]:

                        st.write(
                            reminder["description"]
                        )

                    st.write(
                        f"📅 Date: {reminder['date']}"
                    )

                    if reminder["time"]:

                        st.write(
                            f"🕒 Time: {reminder['time']}"
                        )

                    if reminder["priority"]:

                        st.write(
                            f"⭐ Priority: {reminder['priority']}"
                        )

                    if reminder.get("location"):

                        st.write(
                            f"📍 Location: {reminder['location']}"
                        )

                with col2:

                    days = reminder["days_remaining"]

                    if days < 0:

                        st.error(
                            f"{abs(days)} days overdue"
                        )

                    elif days == 0:

                        st.warning("Due Today")

                    elif days == 1:

                        st.info("Tomorrow")

                    else:

                        st.info(
                            f"{days} days left"
                        )

                    st.caption(reminder["status"])

    st.divider()

    # ----------------------------------
    # FINAL MESSAGE
    # ----------------------------------

    if overdue_count > 0:

        st.warning(
            f"You have {overdue_count} overdue item(s). "
            "Please review them."
        )

    elif today_count > 0:

        st.info(
            f"You have {today_count} item(s) due today."
        )

    else:

        st.success(
            "You're all caught up with your reminders!"
        )
