import argparse
import logging
from pathlib import Path

from attendance_analyzer import analyze_file, save_report


def main():
    parser = argparse.ArgumentParser(description="Analyze employee attendance and productivity.")
    parser.add_argument("input", help="Path to an attendance CSV or XLSX file")
    parser.add_argument("--output", default="output/attendance_report.csv", help="Output CSV or XLSX path")
    parser.add_argument("--late-after", default="09:15", help="Login time after which an employee is late (HH:MM)")
    parser.add_argument("--minimum-hours", type=float, default=7.0, help="Minimum daily hours before a low-hours exception")
    args = parser.parse_args()

    Path("logs").mkdir(exist_ok=True)
    logging.basicConfig(
        filename="logs/attendance_analyzer.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    try:
        report, summary = analyze_file(args.input, args.late_after, args.minimum_hours)
        save_report(report, args.output)
        print("Attendance analysis complete")
        print(f"Employees: {summary['employees']}")
        print(f"Records: {summary['records']}")
        print(f"Attendance rate: {summary['attendance_rate']:.2f}%")
        print(f"Total working hours: {summary['total_working_hours']:.2f}")
        print(f"Absent records: {summary['absent_records']}")
        print(f"Late records: {summary['late_records']}")
        print(f"Low-hours records: {summary['low_hours_records']}")
        print(f"Invalid rows skipped: {summary['invalid_rows']}")
        print(f"Report: {args.output}")
    except Exception as exc:
        logging.exception("Analysis failed")
        parser.error(str(exc))


if __name__ == "__main__":
    main()
