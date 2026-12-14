"""Central configuration settings for the Employee Attendance & Productivity Analyzer."""

from datetime import time
from pathlib import Path

# Base project directories
BASE_DIR = Path(__file__).resolve().parent.parent
SAMPLE_DATA_DIR = BASE_DIR / "sample_data"
OUTPUT_DIR = BASE_DIR / "output"
LOGS_DIR = BASE_DIR / "logs"

DEFAULT_INPUT_FILE = SAMPLE_DATA_DIR / "attendance.csv"
DEFAULT_LOG_FILE = LOGS_DIR / "application.log"

# Business rule thresholds
OFFICIAL_LOGIN_TIME = time(9, 0)       # 09:00 AM
MIN_DAILY_WORKING_HOURS = 7.5          # Minimum expected working hours per day
MIN_ATTENDANCE_PERCENTAGE = 75.0       # Minimum acceptable attendance percentage

# Schema definitions
REQUIRED_COLUMNS = [
    "employee_id",
    "employee_name",
    "date",
    "status",
    "login_time",
    "logout_time",
]

OPTIONAL_COLUMNS = [
    "hours_worked",
    "department",
]

VALID_STATUSES = {"Present", "Absent", "Late", "Leave"}
WORKING_STATUSES = {"Present", "Late"}
NON_WORKING_STATUSES = {"Absent", "Leave"}

# Supported input formats and date/time parsing formats
SUPPORTED_EXTENSIONS = {".csv", ".xlsx"}
DATE_FORMATS = ["%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%Y/%m/%d"]
TIME_FORMATS = ["%H:%M", "%H:%M:%S", "%I:%M %p", "%I:%M:%S %p"]