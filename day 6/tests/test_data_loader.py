"""Tests for CSV and XLSX loading in data_loader.py."""

import pandas as pd
import pytest

from employee_attendence_analyzer.data_loader import load_attendance_file


@pytest.fixture
def sample_records() -> list[dict[str, str]]:
    return [
        {
            "employee_id": "EMP001",
            "employee_name": "Aarav Sharma",
            "date": "2026-11-02",
            "status": "Present",
            "login_time": "09:00",
            "logout_time": "17:30",
            "hours_worked": "",
            "department": "Engineering",
        }
    ]


def test_load_valid_csv(tmp_path, sample_records):
    csv_file = tmp_path / "attendance.csv"
    pd.DataFrame(sample_records).to_csv(csv_file, index=False)

    df = load_attendance_file(csv_file)
    assert len(df) == 1
    assert df.loc[0, "employee_id"] == "EMP001"
    assert df.loc[0, "status"] == "Present"


def test_load_valid_xlsx(tmp_path, sample_records):
    xlsx_file = tmp_path / "attendance.xlsx"
    pd.DataFrame(sample_records).to_excel(xlsx_file, index=False, engine="openpyxl")

    df = load_attendance_file(xlsx_file)
    assert len(df) == 1
    assert df.loc[0, "employee_name"] == "Aarav Sharma"


def test_load_missing_optional_columns(tmp_path):
    csv_file = tmp_path / "minimal.csv"
    df_in = pd.DataFrame(
        [
            {
                "employee_id": "EMP002",
                "employee_name": "Priya Nair",
                "date": "2026-11-02",
                "status": "Present",
                "login_time": "09:00",
                "logout_time": "17:00",
            }
        ]
    )
    df_in.to_csv(csv_file, index=False)

    df = load_attendance_file(csv_file)
    assert "hours_worked" in df.columns
    assert "department" in df.columns


def test_load_missing_required_columns_raises(tmp_path):
    bad_csv = tmp_path / "missing_cols.csv"
    pd.DataFrame([{"employee_id": "EMP001", "date": "2026-11-02"}]).to_csv(
        bad_csv, index=False
    )

    with pytest.raises(ValueError, match="Missing required columns"):
        load_attendance_file(bad_csv)


def test_load_nonexistent_file_raises(tmp_path):
    missing_file = tmp_path / "does_not_exist.csv"
    with pytest.raises(FileNotFoundError):
        load_attendance_file(missing_file)


def test_load_unsupported_extension_raises(tmp_path):
    txt_file = tmp_path / "attendance.txt"
    txt_file.write_text("dummy content", encoding="utf-8")

    with pytest.raises(ValueError, match="Unsupported file format"):
        load_attendance_file(txt_file)