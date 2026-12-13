import logging
from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = {"employee_id", "name", "date", "status"}
VALID_STATUSES = {"present", "absent", "leave", "holiday"}


def read_attendance(path):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path)
    raise ValueError("Input must be a CSV or Excel (.xlsx/.xls) file")


def clean_and_validate(data):
    data = data.copy()
    data.columns = [str(col).strip().lower().replace(" ", "_") for col in data.columns]
    missing = REQUIRED_COLUMNS - set(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    if "department" not in data.columns:
        data["department"] = "Unassigned"
    if "hours_worked" not in data.columns:
        data["hours_worked"] = pd.NA
    if "login_time" not in data.columns:
        data["login_time"] = pd.NA
    if "logout_time" not in data.columns:
        data["logout_time"] = pd.NA

    data["employee_id"] = data["employee_id"].astype("string").str.strip()
    data["name"] = data["name"].astype("string").str.strip()
    data["department"] = data["department"].fillna("Unassigned").astype(str).str.strip()
    data["status"] = data["status"].astype("string").str.strip().str.lower()
    data["date"] = pd.to_datetime(data["date"], errors="coerce").dt.normalize()

    hours = pd.to_numeric(data["hours_worked"], errors="coerce")
    login = pd.to_datetime(data["login_time"].astype("string"), format="%H:%M", errors="coerce")
    logout = pd.to_datetime(data["logout_time"].astype("string"), format="%H:%M", errors="coerce")
    calculated = (logout - login).dt.total_seconds() / 3600
    calculated = calculated.where(calculated >= 0, calculated + 24)
    data["hours_worked"] = hours.fillna(calculated)

    valid = (
        data["employee_id"].notna()
        & data["employee_id"].ne("")
        & data["name"].notna()
        & data["name"].ne("")
        & data["date"].notna()
        & data["status"].isin(VALID_STATUSES)
    )
    invalid_count = int((~valid).sum())
    if invalid_count:
        logging.warning("Skipped %s invalid rows", invalid_count)
    data = data.loc[valid].copy()

    data["hours_worked"] = data["hours_worked"].fillna(0).clip(lower=0)
    data.loc[data["status"] != "present", "hours_worked"] = 0
    data = data.drop_duplicates(subset=["employee_id", "date"], keep="last")
    data["login_parsed"] = pd.to_datetime(data["login_time"].astype("string"), format="%H:%M", errors="coerce")
    return data, invalid_count


def build_report(data, late_after="09:15", minimum_hours=7.0):
    late_limit = pd.to_datetime(late_after, format="%H:%M", errors="raise").time()
    data = data.copy()
    data["is_present"] = data["status"].eq("present")
    data["is_absent"] = data["status"].eq("absent")
    data["is_late"] = data["is_present"] & data["login_parsed"].dt.time.gt(late_limit)
    data["is_low_hours"] = data["is_present"] & data["hours_worked"].lt(minimum_hours)

    report = data.groupby(["employee_id", "name", "department"], dropna=False).agg(
        total_records=("date", "count"),
        present_days=("is_present", "sum"),
        absent_days=("is_absent", "sum"),
        total_working_hours=("hours_worked", "sum"),
        late_days=("is_late", "sum"),
        low_hours_days=("is_low_hours", "sum"),
    ).reset_index()
    report["attendance_percentage"] = (report["present_days"] / report["total_records"] * 100).round(2)
    report["total_working_hours"] = report["total_working_hours"].round(2)
    report["exceptions"] = report.apply(
        lambda row: ", ".join(
            label for label, count in [
                ("absent", row["absent_days"]),
                ("late", row["late_days"]),
                ("low_hours", row["low_hours_days"]),
            ] if count > 0
        ) or "none",
        axis=1,
    )
    return report.sort_values(["department", "employee_id"]).reset_index(drop=True), data


def analyze_file(path, late_after="09:15", minimum_hours=7.0):
    raw = read_attendance(path)
    clean, invalid_count = clean_and_validate(raw)
    if clean.empty:
        raise ValueError("No valid attendance records were found")
    report, detail = build_report(clean, late_after, minimum_hours)
    summary = {
        "employees": int(report["employee_id"].nunique()),
        "records": int(len(detail)),
        "attendance_rate": float(detail["is_present"].mean() * 100),
        "total_working_hours": float(detail["hours_worked"].sum()),
        "absent_records": int(detail["is_absent"].sum()),
        "late_records": int(detail["is_late"].sum()),
        "low_hours_records": int(detail["is_low_hours"].sum()),
        "invalid_rows": invalid_count,
    }
    logging.info("Analysis completed: %s", summary)
    return report, summary


def save_report(report, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() == ".csv":
        report.to_csv(path, index=False)
    elif path.suffix.lower() in {".xlsx", ".xls"}:
        report.to_excel(path, index=False)
    else:
        raise ValueError("Output must use .csv, .xlsx, or .xls")
    logging.info("Report saved to %s", path)
