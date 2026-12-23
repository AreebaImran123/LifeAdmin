
from database.db import get_connection


# 1. ADD APPOINTMENT
def add_appointment(title, description, appointment_date,
                    appointment_time, location):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO appointments
        (title, description, appointment_date,
         appointment_time, location, status)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        title,
        description,
        appointment_date,
        appointment_time,
        location,
        "Scheduled"
    ))

    conn.commit()
    conn.close()


# 2. GET ALL APPOINTMENTS
def get_appointments():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM appointments
        ORDER BY appointment_date ASC, appointment_time ASC
    """)

    appointments = cursor.fetchall()

    conn.close()

    return appointments


# 3. UPDATE APPOINTMENT
def update_appointment(appointment_id, title, description,
                       appointment_date, appointment_time,
                       location, status):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE appointments
        SET title = ?,
            description = ?,
            appointment_date = ?,
            appointment_time = ?,
            location = ?,
            status = ?
        WHERE appointment_id = ?
    """, (
        title,
        description,
        appointment_date,
        appointment_time,
        location,
        status,
        appointment_id
    ))

    conn.commit()
    conn.close()


# 4. DELETE APPOINTMENT
def delete_appointment(appointment_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM appointments
        WHERE appointment_id = ?
    """, (appointment_id,))

    conn.commit()
    conn.close()
