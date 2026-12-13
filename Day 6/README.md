# Employee Attendance & Productivity Analyzer

A command-line Python application that loads CSV/XLSX attendance data, validates and cleans records, calculates employee attendance and working-hour metrics, flags attendance exceptions, and exports a summary report.

## Requirements

- Python 3.9+
- Dependencies in `requirements.txt`

## Setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Input format

Required columns: `employee_id`, `name`, `date`, `status`.

Optional columns: `department`, `login_time`, `logout_time`, `hours_worked`.

Allowed statuses: `present`, `absent`, `leave`, `holiday`. If `hours_worked` is missing, it is calculated from login/logout times. Overnight shifts are supported. Duplicate employee/date records keep the last row. Invalid required fields and unsupported statuses are skipped and counted. Non-present records have zero working hours.

## Run

```bash
python main.py data/sample_attendance.csv
python main.py data/sample_attendance.csv --output output/report.xlsx --late-after 09:15 --minimum-hours 7
```

The default output is `output/attendance_report.csv`. A log is written to `logs/attendance_analyzer.log`. The console displays a concise aggregate summary.

## Metrics and exception rules

- Attendance percentage = present records / valid attendance records × 100. Leave and holidays remain in the denominator; absent records count as not present.
- Total working hours are summed for present records.
- Late: login time strictly later than the configured threshold (default 09:15).
- Low hours: present record with fewer than the configured minimum (default 7.0 hours).
- Absent: status is `absent`.

This is an attendance summary, not a measure of overall employee performance.

## Tests

```bash
pytest -q
```

Tests cover invalid-row removal, time-derived hours, exception detection, required-column validation, and duplicate handling.

## Team allocation

- Participant 1: input structure, file loading, cleaning, and validation (`read_attendance`, `clean_and_validate`).
- Participant 2: calculations, report export, logging, integration, and tests (`build_report`, `analyze_file`, `save_report`, `main.py`).

## AI-assisted development evidence

Example prompts used during development:
1. "Design validation rules for a CSV/XLSX employee attendance analyzer using pandas."
2. "Generate edge-case tests for date parsing, duplicate employee-day rows, missing values, late arrivals, and low working hours."
3. "Review the attendance percentage denominator and exception calculations for consistency."

AI-assisted improvements verified: input normalization, invalid-row accounting, overnight duration calculation, duplicate handling, configurable exception thresholds, and automated tests. Run `pytest -q` to verify the included test suite.

## Demo outline (5–10 minutes)

1. Show the sample CSV and explain required/optional columns.
2. Run the default command and review the console summary.
3. Open the generated report and identify an absent, late, and low-hours exception.
4. Run with XLSX output and alternate thresholds.
5. Run tests and show the application log.
