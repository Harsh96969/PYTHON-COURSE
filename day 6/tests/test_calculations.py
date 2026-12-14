"""Tests for attendance percentage, working hours, and exception detection."""

import pandas as pd
import pytest

from employee_attendence_analyzer.calculations import (
    calculate_employee_summary,
    identify_exceptions,
)


@pytest.fixture
def sample_valid_df() -> pd.DataFrame:
    return pd.DataFrame(
        [
            # EMP001: 1 Present (8.5h), 1 Late (8.0h), 1 Absent (0h), 1 Leave (0h)
            # Attendance % = (1 + 1) / (1 + 1 + 1) * 100 = 66.67% (< 75% -> Low Attendance)
            # Total hours = 16.5, Avg hours = 16.5 / 2 = 8.25
            {
                "employee_id": "EMP001",
                "employee_name": "Aarav Sharma",
                "date": "2026-11-02",
                "status": "Present",
                "login_time": "09:00",
                "logout_time": "17:30",
                "hours_worked": "",
                "department": "Engineering",
            },
            {
                "employee_id": "EMP001",
                "employee_name": "Aarav Sharma",
                "date": "2026-11-03",
                "status": "Late",
                "login_time": "09:30",
                "logout_time": "17:30",
                "hours_worked": "",
                "department": "Engineering",
            },
            {
                "employee_id": "EMP001",
                "employee_name": "Aarav Sharma",
                "date": "2026-11-04",
                "status": "Absent",
                "login_time": "",
                "logout_time": "",
                "hours_worked": "",
                "department": "Engineering",
            },
            {
                "employee_id": "EMP001",
                "employee_name": "Aarav Sharma",
                "date": "2026-11-05",
                "status": "Leave",
                "login_time": "",
                "logout_time": "",
                "hours_worked": "",
                "department": "Engineering",
            },
            # EMP002: Only Leave records -> denominator 0 -> 0.0% attendance, no Low Attendance flag
            {
                "employee_id": "EMP002",
                "employee_name": "Sneha Kulkarni",
                "date": "2026-11-02",
                "status": "Leave",
                "login_time": "",
                "logout_time": "",
                "hours_worked": "",
                "department": "HR",
            },
            # EMP003: Manual hours_worked = 6.0 (< 7.5 -> Low Working Hours)
            {
                "employee_id": "EMP003",
                "employee_name": "Priya Nair",
                "date": "2026-11-02",
                "status": "Present",
                "login_time": "09:00",
                "logout_time": "17:30",
                "hours_worked": "6.0",
                "department": "Sales",
            },
        ]
    )


def test_employee_summary_metrics(sample_valid_df):
    summary = calculate_employee_summary(sample_valid_df).set_index("employee_id")

    emp1 = summary.loc["EMP001"]
    assert emp1["present_days"] == 1
    assert emp1["late_days"] == 1
    assert emp1["absent_days"] == 1
    assert emp1["leave_days"] == 1
    assert emp1["total_working_days"] == 3
    assert emp1["total_working_hours"] == pytest.approx(16.5)
    assert emp1["average_working_hours"] == pytest.approx(8.25)
    assert emp1["attendance_percentage"] == pytest.approx(66.67)


def test_leave_only_employee_zero_denominator(sample_valid_df):
    summary = calculate_employee_summary(sample_valid_df).set_index("employee_id")

    emp2 = summary.loc["EMP002"]
    assert emp2["total_working_days"] == 0
    assert emp2["leave_days"] == 1
    assert emp2["attendance_percentage"] == 0.0
    assert emp2["average_working_hours"] == 0.0


def test_manual_hours_worked_precedence(sample_valid_df):
    summary = calculate_employee_summary(sample_valid_df).set_index("employee_id")
    assert summary.loc["EMP003", "total_working_hours"] == pytest.approx(6.0)


def test_exception_detection(sample_valid_df):
    summary = calculate_employee_summary(sample_valid_df)
    exceptions = identify_exceptions(sample_valid_df, summary)

    emp1_types = set(exceptions.loc[exceptions["employee_id"] == "EMP001", "exception_type"])
    assert {"Absent", "Late", "Low Attendance"}.issubset(emp1_types)

    # Leave-only employee should not be flagged for Low Attendance
    emp2_exceptions = exceptions.loc[exceptions["employee_id"] == "EMP002"]
    assert emp2_exceptions.empty

    # EMP003 worked 6.0 hours (< 7.5)
    emp3_types = set(exceptions.loc[exceptions["employee_id"] == "EMP003", "exception_type"])
    assert "Low Working Hours" in emp3_types