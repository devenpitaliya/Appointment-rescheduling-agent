from langchain.tools import tool
import database
import datetime

@tool
def get_appointment_tool(user_id: int = 1):
    """
    Fetches the current active appointment for the user.
    Returns the appointment details or None if no active appointment found.
    """
    # For simplicity, we assume user_id is always 1 or handled by the DB logic implicitly for this single-user demo
    # But to be robust, we can query the DB.
    # The existing database.get_appointment() doesn't take args, let's use it.
    appt = database.get_appointment()
    if appt:
        return {"id": appt[0], "time": appt[1]}
    return None

@tool
def get_available_slots_tool(current_booking_time: str):
    """
    Checks for available slots earlier than the current booking time.
    Args:
        current_booking_time: The current appointment time string (YYYY-MM-DD HH:MM:SS).
    Returns:
        A list of available slot strings.
    """
    return database.get_available_slots(current_booking_time)

@tool
def reschedule_appointment_tool(appointment_id: int, new_time: str):
    """
    Reschedules the appointment to the new time.
    Args:
        appointment_id: The ID of the appointment to update.
        new_time: The new time to set (YYYY-MM-DD HH:MM:SS).
    Returns:
        True if successful, False otherwise.
    """
    return database.reschedule_appointment(appointment_id, new_time)
