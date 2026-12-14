"""Data cleaning and validation module for employee attendance records."""

from datetime import datetime, time
from typing import Dict, List, Optional, Tuple

import pandas as pd

from .config import (
    DATE_FORMATS,
    NON_WORKING_STATUSES,
    OPTIONAL_COLUMNS,
    REQUIRED_COLUMNS,
    TIME_FORMATS,
    VALID_STATUSES,
    WORKING_STATUSES,
)
from .logger_config import setup_logger

logger = setup_logger()


def _parse_date(date_str: str) -> Optional[str]:
    """Validate and standardize a date string into YYYY-MM-DD format."""
    if not date_str:
        return None
    for fmt in DATE_FORMATS:
        try:
            parsed = datetime.strptime(date_str.strip(), fmt)
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


def _parse_time(time_str: str) -> Optional[time]:
    """Validate and parse a time string into a datetime.time object."""
    if not time_str:
        return None
    for fmt in TIME_FORMATS:
        try:
            return datetime.strptime(time_str.strip(), fmt).time()
        except ValueError:
            continue
    return None


def _parse_hours(hours_str: str) -> Tuple[bool, Optional[float]]:
    """Validate optional hours_worked field. Returns (is_valid, parsed_float)."""
    if not hours_str:
        return True, None
    try:
        val = float(hours_str)
    except ValueError:
        return False, None

    if pd.isna(val) or val < 0 or val > 24:
        return False, None
    return True, round(val, 2)


def validate_attendance(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Clean and validate attendance rows.

    Returns:
        valid_df: DataFrame of validated, deduplicated records.
        invalid_df: DataFrame of rejected records with an 'invalid_reason' column.
    """
    logger.info("Starting validation on %d attendance records.", len(df))

    working_df = df.copy()
    for col in REQUIRED_COLUMNS + OPTIONAL_COLUMNS:
        if col not in working_df.columns:
            working_df[col] = ""
        working_df[col] = working_df[col].fillna("").astype(str).str.strip()

    valid_rows: List[Dict[str, object]] = []
    invalid_rows: List[Dict[str, object]] = []
    seen_employee_dates = set()

    for idx, row in working_df.iterrows():
        reasons: List[str] = []

        emp_id = row["employee_id"]
        emp_name = row["employee_name"]
        raw_date = row["date"]
        raw_status = row["status"]
        raw_login = row["login_time"]
        raw_logout = row["logout_time"]
        raw_hours = row["hours_worked"]
        department = row["department"] if row["department"] else "Unassigned"

        # 1. Check mandatory text fields
        if not emp_id:
            reasons.append("Missing employee_id")
        if not emp_name:
            reasons.append("Missing employee_name")
        if not raw_date:
            reasons.append("Missing date")
        if not raw_status:
            reasons.append("Missing attendance status")

        # 2. Validate date
        normalized_date = _parse_date(raw_date)
        if raw_date and not normalized_date:
            reasons.append(f"Invalid date format: '{raw_date}'")

        # 3. Standardize and validate status
        standardized_status = raw_status.title() if raw_status else ""
        if raw_status and standardized_status not in VALID_STATUSES:
            reasons.append(f"Unsupported attendance status: '{raw_status}'")

        # 4. Validate login and logout times
        parsed_login = _parse_time(raw_login)
        parsed_logout = _parse_time(raw_logout)

        if raw_login and parsed_login is None:
            reasons.append(f"Invalid login_time format: '{raw_login}'")
        if raw_logout and parsed_logout is None:
            reasons.append(f"Invalid logout_time format: '{raw_logout}'")

        # Working statuses require both login and logout times unless valid hours_worked is supplied
        hours_valid, parsed_hours = _parse_hours(raw_hours)
        if not hours_valid:
            reasons.append(f"Invalid or negative hours_worked: '{raw_hours}'")

        if standardized_status in WORKING_STATUSES:
            if parsed_login is None and parsed_hours is None:
                reasons.append("Missing login_time for working status")
            if parsed_logout is None and parsed_hours is None:
                reasons.append("Missing logout_time for working status")
            if (parsed_login is None) != (parsed_logout is None):
                reasons.append("Incomplete login/logout time pair")

        # 5. Check logout time earlier than login time
        if parsed_login is not None and parsed_logout is not None:
            if parsed_logout < parsed_login:
                reasons.append(
                    f"Logout time ({raw_logout}) is earlier than login time ({raw_login})"
                )

        # 6. Check duplicate (employee_id, date) for otherwise valid records
        if not reasons and emp_id and normalized_date:
            record_key = (emp_id, normalized_date)
            if record_key in seen_employee_dates:
                reasons.append(
                    f"Duplicate attendance record for employee '{emp_id}' on {normalized_date}"
                )
                logger.warning(
                    "Row %s flagged as duplicate for employee '%s' on %s",
                    idx + 2,
                    emp_id,
                    normalized_date,
                )
            else:
                seen_employee_dates.add(record_key)

        if reasons:
            reason_text = "; ".join(reasons)
            logger.warning("Row %s invalid: %s", idx + 2, reason_text)
            invalid_record = row.to_dict()
            invalid_record["invalid_reason"] = reason_text
            invalid_rows.append(invalid_record)
        else:
            valid_rows.append(
                {
                    "employee_id": emp_id,
                    "employee_name": emp_name,
                    "date": normalized_date,
                    "status": standardized_status,
                    "login_time": parsed_login.strftime("%H:%M") if parsed_login else "",
                    "logout_time": parsed_logout.strftime("%H:%M") if parsed_logout else "",
                    "hours_worked": parsed_hours if parsed_hours is not None else "",
                    "department": department,
                }
            )

    valid_columns = REQUIRED_COLUMNS + OPTIONAL_COLUMNS
    invalid_columns = valid_columns + ["invalid_reason"]

    valid_df = pd.DataFrame(valid_rows, columns=valid_columns)
    invalid_df = pd.DataFrame(invalid_rows, columns=invalid_columns)

    logger.info(
        "Validation complete: %d valid records, %d invalid records.",
        len(valid_df),
        len(invalid_df),
    )
    return valid_df, invalid_df