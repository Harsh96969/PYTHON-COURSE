"""Tests for record validation, standardization, and deduplication in validator.py."""

import pandas as pd
import pytest

from employee_attendence_analyzer.validator import validate_attendance


def _make_df(rows: list[dict[str, str]]) -> pd.DataFrame:
    base = {
        "employee_id": "EMP001",
        "employee_name": "Aarav Sharma",
        "date": "2026-11-02",
        "status": "Present",
        "login_time": "09:00",
        "logout_time": "17:30",
        "hours_worked": "",
        "department": "Engineering",
    }
    full_rows = [{**base, **r} for r in rows]
    return pd.DataFrame(full_rows)


@pytest.mark.parametrize(
    "raw_status,expected_status",
    [
        ("present", "Present"),
        ("PRESENT", "Present"),
        ("  Late  ", "Late"),
        ("absent", "Absent"),
        ("LEAVE", "Leave"),
    ],
)
def test_status_standardization_and_trimming(raw_status, expected_status):
    df = _make_df(
        [
            {
                "employee_name": "  Aarav Sharma  ",
                "status": raw_status,
                "login_time": "09:00" if expected_status in {"Present", "Late"} else "",
                "logout_time": "17:30" if expected_status in {"Present", "Late"} else "",
            }
        ]
    )
    valid_df, invalid_df = validate_attendance(df)
    assert len(valid_df) == 1
    assert len(invalid_df) == 0
    assert valid_df.loc[0, "status"] == expected_status
    assert valid_df.loc[0, "employee_name"] == "Aarav Sharma"


@pytest.mark.parametrize(
    "bad_override,expected_reason_fragment",
    [
        ({"employee_id": ""}, "Missing employee_id"),
        ({"date": ""}, "Missing date"),
        ({"date": "invalid-date"}, "Invalid date format"),
        ({"status": "WorkFromHome"}, "Unsupported attendance status"),
        ({"login_time": "25:99"}, "Invalid login_time format"),
        ({"login_time": "18:00", "logout_time": "09:00"}, "earlier than login time"),
        ({"hours_worked": "-2.5"}, "Invalid or negative hours_worked"),
    ],
)
def test_invalid_record_detection(bad_override, expected_reason_fragment):
    df = _make_df([bad_override])
    valid_df, invalid_df = validate_attendance(df)

    assert len(valid_df) == 0
    assert len(invalid_df) == 1
    assert expected_reason_fragment in invalid_df.loc[0, "invalid_reason"]


def test_duplicate_records_keep_first_valid():
    df = _make_df(
        [
            {"employee_id": "EMP001", "date": "2026-11-02", "login_time": "09:00", "logout_time": "17:30"},
            {"employee_id": "EMP001", "date": "2026-11-02", "login_time": "09:15", "logout_time": "18:00"},
        ]
    )
    valid_df, invalid_df = validate_attendance(df)

    assert len(valid_df) == 1
    assert valid_df.loc[0, "login_time"] == "09:00"
    assert len(invalid_df) == 1
    assert "Duplicate attendance record" in invalid_df.loc[0, "invalid_reason"]