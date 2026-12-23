from pathlib import Path
import streamlit as st
from datetime import date

from pages.dashboard import show_dashboard
from pages.task_page import show_my_tasks
from pages.appointment_page import show_appointments
from pages.deadline_page import show_deadlines
from pages.reminder_page import show_reminders
from pages.analytics_page import show_analytics


from database.db import initialize_database
# Initialize database tables
initialize_database()


# Page configuration
st.set_page_config(
    page_title="LifeAdmin",
    page_icon="🌿",
    layout="wide"
)

def load_css():
    css_path = Path(__file__).parent / "assets" / "style.css"

    with open(css_path, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

load_css()


# Application title
st.sidebar.title("LifeAdmin")
st.sidebar.caption("Personal Management System")

# # Welcome section
# st.write(
#     "Welcome to LifeAdmin! "
#     "Manage your tasks, appointments, "
#     "deadlines and personal commitments "
#     "in one place."
# )

# # Today's date
# st.info(f"Today's Date: {date.today().strftime('%d %B %Y')}")

# # Sidebar navigation
# st.sidebar.title("LifeAdmin")
# st.sidebar.write("Personal Management System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "My Tasks",
        "Appointments",
        "Deadlines",
        "Reminders",
        "Analytics"
    ]
)

# Main content area
if page == "Dashboard":
    show_dashboard()

elif page == "My Tasks":
    show_my_tasks()

elif page == "Appointments":
    show_appointments()

elif page == "Deadlines":
    show_deadlines()

elif page == "Reminders":
    show_reminders()

elif page == "Analytics":
    show_analytics()


# 5. Sidebar footer
st.sidebar.divider()
st.sidebar.caption("LifeAdmin | Personal Productivity Planner")
