import pandas as pd
import pytest

from attendance_analyzer import clean_and_validate, build_report


def sample_data():
    return pd.DataFrame([
        {"employee_id": "E01", "name": "Asha", "date": "2026-12-01", "status": "present", "login_time": "09:30", "logout_time": "17:30"},
        {"employee_id": "E01", "name": "Asha", "date": "2026-12-02", "status": "absent"},
        {"employee_id": "E02", "name": "Ravi", "date": "2026-12-01", "status": "present", "hours_worked": 6.5, "login_time": "08:55"},
        {"employee_id": "", "name": "Invalid", "date": "2026-12-01", "status": "present"},
    ])


def test_invalid_rows_are_removed():
    clean, invalid = clean_and_validate(sample_data())
    assert len(clean) == 3
    assert invalid == 1


def test_hours_calculated_from_login_logout():
    clean, _ = clean_and_validate(sample_data())
    assert clean.loc[clean.employee_id == "E01", "hours_worked"].iloc[0] == 8


def test_report_flags_absence_late_and_low_hours():
    clean, _ = clean_and_validate(sample_data())
    report, _ = build_report(clean, late_after="09:15", minimum_hours=7)
    asha = report.loc[report.employee_id == "E01"].iloc[0]
    ravi = report.loc[report.employee_id == "E02"].iloc[0]
    assert asha.absent_days == 1
    assert asha.late_days == 1
    assert ravi.low_hours_days == 1


def test_missing_required_column_fails():
    with pytest.raises(ValueError, match="Missing required columns"):
        clean_and_validate(pd.DataFrame({"employee_id": ["E1"]}))


def test_duplicate_employee_date_keeps_last_record():
    data = pd.DataFrame([
        {"employee_id": "E1", "name": "Sam", "date": "2026-12-01", "status": "absent"},
        {"employee_id": "E1", "name": "Sam", "date": "2026-12-01", "status": "present", "hours_worked": 8},
    ])
    clean, _ = clean_and_validate(data)
    assert len(clean) == 1
    assert clean.iloc[0].status == "present"
