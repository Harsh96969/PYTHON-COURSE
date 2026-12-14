"""Tests for report file generation in reporting.py."""

import pandas as pd

from employee_attendence_analyzer.calculations import (
    calculate_employee_summary,
    identify_exceptions,
)
from employee_attendence_analyzer.reporting import generate_reports
from employee_attendence_analyzer.validator import validate_attendance


def test_generate_all_reports(tmp_path):
    raw_df = pd.DataFrame(
        [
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
                "employee_id": "",
                "employee_name": "Invalid Row",
                "date": "2026-11-02",
                "status": "Present",
                "login_time": "09:00",
                "logout_time": "17:30",
                "hours_worked": "",
                "department": "Engineering",
            },
        ]
    )

    valid_df, invalid_df = validate_attendance(raw_df)
    summary_df = calculate_employee_summary(valid_df)
    exceptions_df = identify_exceptions(valid_df, summary_df)

    files = generate_reports(
        valid_df=valid_df,
        invalid_df=invalid_df,
        summary_df=summary_df,
        exceptions_df=exceptions_df,
        output_dir=tmp_path,
    )

    expected_filenames = {
        "cleaned_attendance.csv",
        "invalid_records.csv",
        "employee_summary.csv",
        "attendance_exceptions.csv",
        "employee_summary.xlsx",
    }
    actual_filenames = {p.name for p in files.values()}
    assert expected_filenames.issubset(actual_filenames)

    for path in files.values():
        assert path.exists()
        assert path.stat().st_size > 0