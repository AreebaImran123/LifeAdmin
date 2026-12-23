
import streamlit as st
import pandas as pd

from modules.analytics import (
    get_task_summary,
    get_weekly_productivity,
    get_priority_distribution
)


def show_analytics():

    st.title("Analytics")
    st.write("Track your productivity and task progress.")

    # Get data from database
    summary = get_task_summary()
    weekly_data = get_weekly_productivity()
    priority_data = get_priority_distribution()

    # Main statistics
    st.subheader("Task Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Tasks",
        summary["total_tasks"]
    )

    col2.metric(
        "Completed Tasks",
        summary["completed_tasks"]
    )

    col3.metric(
        "Pending Tasks",
        summary["pending_tasks"]
    )

    # Completion percentage
    st.subheader("Task Completion Progress")

    percentage = summary["completion_percentage"]

    st.progress(int(percentage))
    st.write(f"Completion Rate: **{percentage}%**")

    # Weekly productivity
    st.subheader("Weekly Productivity")

    weekly_df = pd.DataFrame(weekly_data)
    weekly_df["Date"] = pd.to_datetime(weekly_df["Date"])

    st.bar_chart(
        weekly_df,
        x="Date",
        y="Completed Tasks"
    )

    # Priority distribution
    st.subheader("Priority Distribution")

    priority_df = pd.DataFrame(priority_data)

    st.bar_chart(
        priority_df,
        x="Priority",
        y="Tasks"
    )
