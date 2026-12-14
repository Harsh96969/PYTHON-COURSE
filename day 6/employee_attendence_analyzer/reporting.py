"""Report generation and console summary output module."""

from pathlib import Path
from typing import Dict, Union

import pandas as pd

from .calculations import add_calculated_hours
from .config import OUTPUT_DIR
from .logger_config import setup_logger

logger = setup_logger()


def generate_reports(
    valid_df: pd.DataFrame,
    invalid_df: pd.DataFrame,
    summary_df: pd.DataFrame,
    exceptions_df: pd.DataFrame,
    output_dir: Union[str, Path] = OUTPUT_DIR,
) -> Dict[str, Path]:
    """Export all CSV and XLSX reports to the specified output directory."""
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    generated_files: Dict[str, Path] = {}

    try:
        cleaned_export_df = add_calculated_hours(valid_df)

        cleaned_csv = out_path / "cleaned_attendance.csv"
        cleaned_export_df.to_csv(cleaned_csv, index=False)
        generated_files["cleaned_attendance"] = cleaned_csv

        invalid_csv = out_path / "invalid_records.csv"
        invalid_df.to_csv(invalid_csv, index=False)
        generated_files["invalid_records"] = invalid_csv

        summary_csv = out_path / "employee_summary.csv"
        summary_df.to_csv(summary_csv, index=False)
        generated_files["employee_summary_csv"] = summary_csv

        exceptions_csv = out_path / "attendance_exceptions.csv"
        exceptions_df.to_csv(exceptions_csv, index=False)
        generated_files["attendance_exceptions"] = exceptions_csv

        logger.info("Generated CSV reports in %s", out_path)
    except Exception as exc:
        logger.error("Failed to generate CSV reports: %s", exc)
        raise

    # Generate optional Excel report if openpyxl is available
    try:
        summary_xlsx = out_path / "employee_summary.xlsx"
        summary_df.to_excel(summary_xlsx, index=False, engine="openpyxl")
        generated_files["employee_summary_xlsx"] = summary_xlsx
        logger.info("Generated Excel summary report: %s", summary_xlsx)
    except ImportError as exc:
        logger.warning("openpyxl not installed; skipping Excel export: %s", exc)
    except Exception as exc:
        logger.error("Failed to generate Excel summary report: %s", exc)
        raise

    return generated_files


def display_console_summary(
    raw_count: int,
    valid_df: pd.DataFrame,
    invalid_df: pd.DataFrame,
    summary_df: pd.DataFrame,
    exceptions_df: pd.DataFrame,
) -> None:
    """Print key attendance and productivity metrics to the console."""
    total_employees = len(summary_df)
    valid_count = len(valid_df)
    invalid_count = len(invalid_df)

    if not summary_df.empty and summary_df["total_working_days"].sum() > 0:
        attended_total = (summary_df["present_days"] + summary_df["late_days"]).sum()
        working_total = summary_df["total_working_days"].sum()
        overall_attendance_pct = round((attended_total / working_total) * 100.0, 2)
    else:
        overall_attendance_pct = 0.0

    low_attendance_emps = (
        exceptions_df.loc[
            exceptions_df["exception_type"] == "Low Attendance", "employee_name"
        ]
        .unique()
        .tolist()
        if not exceptions_df.empty
        else []
    )

    total_absent_records = (
        int((valid_df["status"] == "Absent").sum()) if not valid_df.empty else 0
    )
    total_late_records = (
        int((exceptions_df["exception_type"] == "Late").sum())
        if not exceptions_df.empty
        else 0
    )

    low_hours_emps = (
        exceptions_df.loc[
            exceptions_df["exception_type"] == "Low Working Hours", "employee_name"
        ]
        .unique()
        .tolist()
        if not exceptions_df.empty
        else []
    )

    print("\n" + "=" * 60)
    print("EMPLOYEE ATTENDANCE & PRODUCTIVITY SUMMARY")
    print("=" * 60)
    print(f"Total employees processed        : {total_employees}")
    print(f"Total attendance records         : {raw_count}")
    print(f"Valid records                    : {valid_count}")
    print(f"Invalid records                  : {invalid_count}")
    print(f"Overall attendance percentage    : {overall_attendance_pct:.2f}%")
    print(f"Total absent records             : {total_absent_records}")
    print(f"Total late records               : {total_late_records}")
    print(
        f"Employees with low attendance    : "
        f"{', '.join(low_attendance_emps) if low_attendance_emps else 'None'}"
    )
    print(
        f"Employees with low working hours : "
        f"{', '.join(low_hours_emps) if low_hours_emps else 'None'}"
    )
    print("=" * 60 + "\n")