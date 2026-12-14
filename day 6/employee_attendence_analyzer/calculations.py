"""Business calculations for working hours, attendance percentages, and exceptions."""

from datetime import datetime, time
from typing import Dict, List

import pandas as pd

from .config import (
    MIN_ATTENDANCE_PERCENTAGE,
    MIN_DAILY_WORKING_HOURS,
    OFFICIAL_LOGIN_TIME,
    WORKING_STATUSES,
)
from .logger_config import setup_logger

logger = setup_logger()


def _parse_hhmm(time_str: str) -> time:
    """Parse a normalized HH:MM or HH:MM:SS time string."""
    fmt = "%H:%M:%S" if len(time_str.split(":")) == 3 else "%H:%M"
    return datetime.strptime(time_str, fmt).time()


def calculate_row_working_hours(row: pd.Series) -> float:
    """Calculate working hours for a single validated record.

    Uses `hours_worked` when a valid numeric value is present; otherwise
    computes the difference between `logout_time` and `login_time`.
    """
    status = str(row.get("status", "")).strip()
    raw_hours = row.get("hours_worked", "")

    # Prefer explicit valid hours_worked if supplied
    if raw_hours != "" and not pd.isna(raw_hours):
        try:
            hours_val = float(raw_hours)
            if hours_val >= 0:
                return round(hours_val, 2)
        except (ValueError, TypeError) as exc:
            logger.error("Calculation error parsing hours_worked '%s': %s", raw_hours, exc)

    if status not in WORKING_STATUSES:
        return 0.0

    login_str = str(row.get("login_time", "")).strip()
    logout_str = str(row.get("logout_time", "")).strip()

    if not login_str or not logout_str:
        return 0.0

    try:
        login_t = _parse_hhmm(login_str)
        logout_t = _parse_hhmm(logout_str)
        base_date = datetime(2000, 1, 1)
        delta = datetime.combine(base_date, logout_t) - datetime.combine(base_date, login_t)
        hours = max(delta.total_seconds() / 3600.0, 0.0)
        return round(hours, 2)
    except Exception as exc:
        logger.error(
            "Error calculating time difference for login='%s', logout='%s': %s",
            login_str,
            logout_str,
            exc,
        )
        return 0.0


def add_calculated_hours(valid_df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of valid_df enriched with `calculated_hours`."""
    df = valid_df.copy()
    if df.empty:
        df["calculated_hours"] = pd.Series(dtype=float)
        return df

    df["calculated_hours"] = df.apply(calculate_row_working_hours, axis=1)
    return df


def calculate_employee_summary(valid_df: pd.DataFrame) -> pd.DataFrame:
    """Compute employee-wise attendance and productivity metrics."""
    summary_columns = [
        "employee_id",
        "employee_name",
        "department",
        "total_recorded_days",
        "total_working_days",
        "present_days",
        "absent_days",
        "late_days",
        "leave_days",
        "total_working_hours",
        "average_working_hours",
        "attendance_percentage",
    ]

    if valid_df.empty:
        logger.warning("No valid records available for employee summary calculation.")
        return pd.DataFrame(columns=summary_columns)

    enriched_df = add_calculated_hours(valid_df)
    summary_records: List[Dict[str, object]] = []

    for emp_id, group in enriched_df.groupby("employee_id", sort=True):
        emp_name = group["employee_name"].iloc[0]
        department = (
            group["department"].iloc[0]
            if "department" in group.columns and group["department"].iloc[0]
            else "Unassigned"
        )

        status_counts = group["status"].value_counts().to_dict()
        present_days = int(status_counts.get("Present", 0))
        late_days = int(status_counts.get("Late", 0))
        absent_days = int(status_counts.get("Absent", 0))
        leave_days = int(status_counts.get("Leave", 0))

        total_recorded_days = len(group)
        # Denominator excludes Leave days per business rule
        total_working_days = present_days + late_days + absent_days
        attended_days = present_days + late_days

        if total_working_days > 0:
            attendance_pct = round((attended_days / total_working_days) * 100.0, 2)
        else:
            attendance_pct = 0.0

        total_hours = round(float(group["calculated_hours"].sum()), 2)
        avg_hours = round(total_hours / attended_days, 2) if attended_days > 0 else 0.0

        summary_records.append(
            {
                "employee_id": emp_id,
                "employee_name": emp_name,
                "department": department,
                "total_recorded_days": total_recorded_days,
                "total_working_days": total_working_days,
                "present_days": present_days,
                "absent_days": absent_days,
                "late_days": late_days,
                "leave_days": leave_days,
                "total_working_hours": total_hours,
                "average_working_hours": avg_hours,
                "attendance_percentage": attendance_pct,
            }
        )

    summary_df = pd.DataFrame(summary_records, columns=summary_columns)
    logger.info("Calculated summary metrics for %d employees.", len(summary_df))
    return summary_df


def identify_exceptions(
    valid_df: pd.DataFrame,
    summary_df: pd.DataFrame,
    official_login_time: time = OFFICIAL_LOGIN_TIME,
    min_daily_hours: float = MIN_DAILY_WORKING_HOURS,
    min_attendance_percentage: float = MIN_ATTENDANCE_PERCENTAGE,
) -> pd.DataFrame:
    """Detect daily and employee-level attendance/productivity exceptions."""
    exception_columns = [
        "employee_id",
        "employee_name",
        "department",
        "date",
        "exception_type",
        "details",
    ]

    if valid_df.empty:
        return pd.DataFrame(columns=exception_columns)

    enriched_df = add_calculated_hours(valid_df)
    exceptions: List[Dict[str, object]] = []

    # 1. Row-level exceptions: Absent, Late, Low Working Hours
    for _, row in enriched_df.iterrows():
        emp_id = row["employee_id"]
        emp_name = row["employee_name"]
        dept = row.get("department", "Unassigned") or "Unassigned"
        rec_date = row["date"]
        status = row["status"]
        login_str = str(row.get("login_time", "")).strip()
        hours = float(row["calculated_hours"])

        if status == "Absent":
            exceptions.append(
                {
                    "employee_id": emp_id,
                    "employee_name": emp_name,
                    "department": dept,
                    "date": rec_date,
                    "exception_type": "Absent",
                    "details": "Employee marked Absent",
                }
            )

        # Preserve explicit Late status and also detect late arrivals beyond official_login_time
        is_late_arrival = False
        if login_str:
            try:
                if _parse_hhmm(login_str) > official_login_time:
                    is_late_arrival = True
            except ValueError:
                pass

        if status == "Late" or (status == "Present" and is_late_arrival):
            login_info = f" (Login: {login_str}, Official: {official_login_time.strftime('%H:%M')})" if login_str else ""
            exceptions.append(
                {
                    "employee_id": emp_id,
                    "employee_name": emp_name,
                    "department": dept,
                    "date": rec_date,
                    "exception_type": "Late",
                    "details": f"Late arrival recorded{login_info}",
                }
            )

        if status in WORKING_STATUSES and hours < min_daily_hours:
            exceptions.append(
                {
                    "employee_id": emp_id,
                    "employee_name": emp_name,
                    "department": dept,
                    "date": rec_date,
                    "exception_type": "Low Working Hours",
                    "details": f"Worked {hours:.2f} hrs (minimum expected: {min_daily_hours:.2f} hrs)",
                }
            )

    # 2. Employee-level exceptions: Low Attendance
    if not summary_df.empty:
        for _, emp in summary_df.iterrows():
            # Only evaluate attendance threshold if employee had at least 1 non-leave working day
            if int(emp["total_working_days"]) > 0 and float(emp["attendance_percentage"]) < min_attendance_percentage:
                exceptions.append(
                    {
                        "employee_id": emp["employee_id"],
                        "employee_name": emp["employee_name"],
                        "department": emp["department"],
                        "date": "Overall",
                        "exception_type": "Low Attendance",
                        "details": (
                            f"Attendance {emp['attendance_percentage']:.2f}% is below "
                            f"threshold of {min_attendance_percentage:.2f}%"
                        ),
                    }
                )

    exceptions_df = pd.DataFrame(exceptions, columns=exception_columns)
    logger.info("Identified %d total attendance exceptions.", len(exceptions_df))
    return exceptions_df