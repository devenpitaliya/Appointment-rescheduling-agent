import sqlite3
import datetime

DB_NAME = "appointments.db"

def init_db():
    """Initializes the database with a dummy appointment."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS appointments
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_name TEXT,
                  appointment_time DATETIME,
                  status TEXT)''')
    
    # Check if we already have data, if not add dummy data
    c.execute("SELECT count(*) FROM appointments")
    if c.fetchone()[0] == 0:
        # Create a booking for today + 4 hours
        now = datetime.datetime.now()
        booking_time = now + datetime.timedelta(hours=4)
        # Round to nearest hour for simplicity
        booking_time = booking_time.replace(minute=0, second=0, microsecond=0)
        
        c.execute("INSERT INTO appointments (user_name, appointment_time, status) VALUES (?, ?, ?)",
                  ("User", booking_time.strftime("%Y-%m-%d %H:%M:%S"), "booked"))
        conn.commit()
        print(f"Initialized DB with appointment at {booking_time}")
    
    conn.close()

def get_appointment():
    """Gets the active appointment for the user."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT id, appointment_time FROM appointments WHERE status='booked' ORDER BY id DESC LIMIT 1")
    row = c.fetchone()
    conn.close()
    return row

def get_available_slots(current_booking_str):
    """
    Returns a slot 2 hours before the current booking.
    In a real app, this would query a calendar.
    """
    try:
        current_time = datetime.datetime.strptime(current_booking_str, "%Y-%m-%d %H:%M:%S")
        new_slot = current_time - datetime.timedelta(hours=2)
        return [new_slot.strftime("%Y-%m-%d %H:%M:%S")]
    except Exception as e:
        print(f"Error calculating slots: {e}")
        return []

def reschedule_appointment(appointment_id, new_time):
    """Updates the appointment time."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE appointments SET appointment_time = ? WHERE id = ?", (new_time, appointment_id))
    conn.commit()
    conn.close()
    return True

if __name__ == "__main__":
    init_db()
