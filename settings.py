
import os
from pathlib import Path
from dotenv import load_dotenv


# ==========================================
# PROJECT DIRECTORY
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")


# ==========================================
# APPLICATION SETTINGS
# ==========================================

APP_NAME = "WaitWise"

APP_TITLE = "Smart Hospital Queue and Waiting Time Predictor"

APP_VERSION = "1.0.0"

APP_DESCRIPTION = """
WaitWise is a smart hospital queue management
and waiting time prediction system.
"""


# ==========================================
# DATABASE SETTINGS
# ==========================================

DATABASE_NAME = "waitwise.db"

DATABASE_PATH = BASE_DIR / DATABASE_NAME


# ==========================================
# MACHINE LEARNING SETTINGS
# ==========================================

MODEL_NAME = "Random Forest Regressor"

MODEL_FILE = "waitwise_model.pkl"

MODEL_PATH = BASE_DIR / MODEL_FILE


# ==========================================
# DATASET SETTINGS
# ==========================================

DATASET_NAME = "sample_patients.csv"

DATASET_PATH = BASE_DIR / DATASET_NAME


# ==========================================
# HOSPITAL DEPARTMENTS
# ==========================================

DEPARTMENTS = [
    "General Medicine",
    "Cardiology",
    "Pediatrics",
    "Dermatology",
    "Orthopedics"
]


# ==========================================
# PATIENT STATUS
# ==========================================

PATIENT_STATUSES = [
    "Waiting",
    "In Consultation",
    "Completed",
    "Cancelled"
]


# ==========================================
# PREDICTION SETTINGS
# ==========================================

DEFAULT_CONSULTATION_TIME = 10

DEFAULT_DOCTORS_AVAILABLE = 1

MAX_WAITING_TIME = 300


# ==========================================
# ADMIN SETTINGS
# ==========================================

ADMIN_USERNAME = os.getenv(
    "WAITWISE_ADMIN_USERNAME",
    "admin"
)

ADMIN_PASSWORD = os.getenv(
    "WAITWISE_ADMIN_PASSWORD",
    "admin123"
)


# ==========================================
# STREAMLIT SETTINGS
# ==========================================

PAGE_TITLE = "WaitWise Hospital System"

PAGE_ICON = "🏥"

LAYOUT = "wide"


# ==========================================
# DATE AND TIME SETTINGS
# ==========================================

DATE_FORMAT = "%Y-%m-%d"

TIME_FORMAT = "%H:%M:%S"


# ==========================================
# CREATE PROJECT DIRECTORY
# ==========================================

BASE_DIR.mkdir(
    parents=True,
    exist_ok=True
)
