
import re
from datetime import datetime, date, time

from settings import (
    DATE_FORMAT,
    TIME_FORMAT,
    PATIENT_STATUSES,
    MAX_WAITING_TIME
)


# ==========================================
# DATE AND TIME FUNCTIONS
# ==========================================

def get_current_date():
    """Return current date."""

    return datetime.now().strftime(DATE_FORMAT)


def get_current_time():
    """Return current time."""

    return datetime.now().strftime(TIME_FORMAT)


def get_current_datetime():
    """Return current date and time."""

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def format_date(date_value):
    """Format a date value."""

    if isinstance(date_value, datetime):
        return date_value.strftime(DATE_FORMAT)

    if isinstance(date_value, date):
        return date_value.strftime(DATE_FORMAT)

    return str(date_value)


def format_time(time_value):
    """Format a time value."""

    if isinstance(time_value, datetime):
        return time_value.strftime(TIME_FORMAT)

    if isinstance(time_value, time):
        return time_value.strftime(TIME_FORMAT)

    return str(time_value)


# ==========================================
# WAITING TIME FUNCTIONS
# ==========================================

def format_waiting_time(minutes):
    """Convert minutes into readable waiting time."""

    minutes = max(0, int(round(minutes)))

    if minutes == 0:
        return "No waiting time"

    if minutes < 60:
        return f"{minutes} minutes"

    hours = minutes // 60
    remaining_minutes = minutes % 60

    if remaining_minutes == 0:
        return f"{hours} hour(s)"

    return f"{hours} hour(s) {remaining_minutes} minutes"


def validate_waiting_time(minutes):
    """Check whether waiting time is within allowed range."""

    try:
        minutes = float(minutes)

        return (
            0 <= minutes <= MAX_WAITING_TIME
        )

    except (TypeError, ValueError):
        return False


# ==========================================
# PATIENT NAME VALIDATION
# ==========================================

def validate_patient_name(name):
    """Validate patient name."""

    if not isinstance(name, str):
        return False

    name = name.strip()

    if len(name) < 2 or len(name) > 100:
        return False

    return bool(
        re.fullmatch(
            r"[A-Za-z][A-Za-z .'-]*",
            name
        )
    )


# ==========================================
# MOBILE NUMBER VALIDATION
# ==========================================

def validate_mobile_number(number):
    """Validate a 10-digit Indian mobile number."""

    if not isinstance(number, str):
        return False

    return bool(
        re.fullmatch(r"[6-9][0-9]{9}", number)
    )


# ==========================================
# AGE VALIDATION
# ==========================================

def validate_age(age):
    """Validate patient age."""

    try:
        age = int(age)

        return 1 <= age <= 120

    except (TypeError, ValueError):
        return False


# ==========================================
# TOKEN VALIDATION
# ==========================================

def validate_token(token):
    """Validate generated queue token format."""

    if not isinstance(token, str):
        return False

    return bool(
        re.fullmatch(
            r"[A-Z]{3}-[0-9]{3,}",
            token.strip().upper()
        )
    )


# ==========================================
# PATIENT STATUS FUNCTIONS
# ==========================================

def validate_patient_status(status):
    """Check whether patient status is valid."""

    return status in PATIENT_STATUSES


def get_status_message(status):
    """Return readable patient status message."""

    messages = {
        "Waiting": "Patient is waiting for consultation.",
        "In Consultation": "Patient consultation is in progress.",
        "Completed": "Patient consultation is completed.",
        "Cancelled": "Patient registration has been cancelled."
    }

    return messages.get(
        status,
        "Unknown patient status."
    )


# ==========================================
# QUEUE POSITION FUNCTION
# ==========================================

def calculate_queue_position(patient_id, queue):
    """Find the position of a patient in a queue."""

    for position, patient in enumerate(queue, start=1):

        if patient["id"] == patient_id:
            return position

    return None


# ==========================================
# DATA FORMAT FUNCTIONS
# ==========================================

def format_patient_details(patient):
    """Format patient dictionary for display."""

    if not patient:
        return {}

    return {
        "Patient ID": patient.get("id", ""),
        "Token": patient.get("token", ""),
        "Name": patient.get("name", ""),
        "Age": patient.get("age", ""),
        "Department": patient.get("department", ""),
        "Status": patient.get("status", ""),
        "Registration Date": patient.get("visit_date", "")
    }


# ==========================================
# GREETING FUNCTION
# ==========================================

def get_greeting():
    """Return greeting based on current time."""

    hour = datetime.now().hour

    if hour < 12:
        return "Good Morning"

    elif hour < 17:
        return "Good Afternoon"

    else:
        return "Good Evening"


# ==========================================
# SAFE TEXT FUNCTION
# ==========================================

def clean_text(text):
    """Remove unwanted spaces from text."""

    if text is None:
        return ""

    return str(text).strip()


# ==========================================
# APPLICATION INFORMATION
# ==========================================

def get_application_info():

    return {
        "Project Name": "WaitWise",
        "Project Title": "Smart Hospital Queue and Waiting Time Predictor",
        "Version": "1.0.0",
        "Technology": "Python, Streamlit, SQLite, Machine Learning",
        "ML Algorithm": "Random Forest Regressor"
    }


# ==========================================
# MAIN TEST
# ==========================================

if __name__ == "__main__":

    print("================================")
    print("       WAITWISE HELPER TEST")
    print("================================")

    print("\nGreeting:", get_greeting())

    print("Current Date:", get_current_date())

    print("Current Time:", get_current_time())

    print(
        "Waiting Time:",
        format_waiting_time(90)
    )

    print(
        "Patient Name Valid:",
        validate_patient_name("Rahul Kumar")
    )

    print(
        "Mobile Number Valid:",
        validate_mobile_number("9876543210")
    )

    print(
        "Age Valid:",
        validate_age(25)
    )

    print(
        "Token Valid:",
        validate_token("GEN-001")
    )

    print("\nHelper functions working successfully!")
