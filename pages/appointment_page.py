import streamlit as st
from datetime import date, time

from modules.appointments import (
    add_appointment,
    get_appointments,
    update_appointment,
    delete_appointment
)


def show_appointments():

    st.title("Appointments")
    st.write("Schedule and manage your important appointments.")

    st.divider()

    # ADD APPOINTMENT SECTION
    st.subheader("Add New Appointment")

    with st.expander("➕ Schedule an Appointment"):

        with st.form("add_appointment_form"):

            title = st.text_input("Appointment Title")

            description = st.text_area("Description")

            appointment_date = st.date_input(
                "Appointment Date",
                value=date.today(),
                min_value=date.today()
            )

            appointment_time = st.time_input(
                "Appointment Time",
                value=time(10, 0)
            )

            location = st.text_input(
                "Location / Meeting Link"
            )

            submit = st.form_submit_button(
                "Save Appointment"
            )

            if submit:

                if not title.strip():

                    st.error("Please enter an appointment title.")

                else:

                    add_appointment(
                        title.strip(),
                        description,
                        appointment_date.isoformat(),
                        appointment_time.strftime("%H:%M"),
                        location.strip()
                    )

                    st.success("Appointment added successfully!")

                    st.rerun()

    st.divider()

    # DISPLAY APPOINTMENTS
    st.subheader("All Appointments")

    appointments = get_appointments()

    if not appointments:

        st.info("No appointments scheduled yet.")

    else:

        for appointment in appointments:

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(
                        f"### {appointment['title']}"
                    )

                    st.write(
                        appointment["description"] or "No description"
                    )

                    st.write(
                        f"📅 Date: {appointment['appointment_date']}"
                    )

                    st.write(
                        f"🕒 Time: {appointment['appointment_time']}"
                    )

                    st.write(
                        f"📍 Location: {appointment['location'] or 'Not specified'}"
                    )

                    st.write(
                        f"Status: {appointment['status']}"
                    )

                with col2:

                    if st.button(
                        "🗑️ Delete",
                        key=f"delete_appointment_{appointment['appointment_id']}"
                    ):

                        delete_appointment(
                            appointment["appointment_id"]
                        )

                        st.success("Appointment deleted!")

                        st.rerun()

    st.divider()

    # EDIT APPOINTMENT SECTION
    st.subheader("Edit Appointment")

    appointments = get_appointments()

    if appointments:

        appointment_options = {
            f"{a['title']} (ID: {a['appointment_id']})":
            a['appointment_id']
            for a in appointments
        }

        selected = st.selectbox(
            "Select Appointment",
            list(appointment_options.keys())
        )

        selected_id = appointment_options[selected]

        selected_appointment = next(
            a for a in appointments
            if a["appointment_id"] == selected_id
        )

        with st.form("edit_appointment_form"):

            new_title = st.text_input(
                "Appointment Title",
                value=selected_appointment["title"]
            )

            new_description = st.text_area(
                "Description",
                value=selected_appointment["description"] or ""
            )

            new_date = st.date_input(
                "Appointment Date",
                value=date.fromisoformat(
                    selected_appointment["appointment_date"]
                )
            )

            new_time = st.time_input(
                "Appointment Time",
                value=time.fromisoformat(
                    selected_appointment["appointment_time"]
                )
            )

            new_location = st.text_input(
                "Location / Meeting Link",
                value=selected_appointment["location"] or ""
            )

            status_options = [
                "Scheduled",
                "Completed",
                "Cancelled"
            ]

            current_status = selected_appointment["status"]

            new_status = st.selectbox(
                "Appointment Status",
                status_options,
                index=status_options.index(current_status)
            )

            update = st.form_submit_button("Update Appointment")

            if update:

                if not new_title.strip():

                    st.error("Appointment title is required.")

                else:

                    update_appointment(
                        selected_id,
                        new_title.strip(),
                        new_description,
                        new_date.isoformat(),
                        new_time.strftime("%H:%M"),
                        new_location.strip(),
                        new_status
                    )

                    st.success("Appointment updated successfully!")

                    st.rerun()

    else:

        st.info("There are no appointments to edit.")
