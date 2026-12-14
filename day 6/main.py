"""Command-line entry point for the Employee Attendance & Productivity Analyzer."""

import argparse
import sys
from pathlib import Path

from employee_attendence_analyzer import (
    calculate_employee_summary,
    display_console_summary,
    generate_reports,
    identify_exceptions,
    load_attendance_file,
    validate_attendance,
)
from employee_attendence_analyzer.config import DEFAULT_INPUT_FILE, OUTPUT_DIR
from employee_attendence_analyzer.logger_config import setup_logger


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Analyze employee attendance and productivity from CSV or XLSX files."
    )
    parser.add_argument(
        "-i",
        "--input",
        type=Path,
        default=DEFAULT_INPUT_FILE,
        help="Path to input CSV or XLSX attendance file (default: sample_data/attendance.csv)",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=OUTPUT_DIR,
        help="Directory where generated reports will be saved (default: output/)",
    )
    return parser.parse_args()


def run_pipeline(input_file: Path, output_dir: Path) -> int:
    """Execute the end-to-end attendance analysis pipeline."""
    logger = setup_logger()
    logger.info("Application started. Input file: %s", input_file)

    try:
        raw_df = load_attendance_file(input_file)
        valid_df, invalid_df = validate_attendance(raw_df)
        summary_df = calculate_employee_summary(valid_df)
        exceptions_df = identify_exceptions(valid_df, summary_df)
        generated_files = generate_reports(
            valid_df=valid_df,
            invalid_df=invalid_df,
            summary_df=summary_df,
            exceptions_df=exceptions_df,
            output_dir=output_dir,
        )

        display_console_summary(
            raw_count=len(raw_df),
            valid_df=valid_df,
            invalid_df=invalid_df,
            summary_df=summary_df,
            exceptions_df=exceptions_df,
        )

        print("Generated report files:")
        for report_name, file_path in generated_files.items():
            print(f"  - {report_name}: {file_path}")

        logger.info("Application completed successfully.")
        return 0

    except (FileNotFoundError, ValueError) as exc:
        logger.error("Input or validation failure: %s", exc)
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        logger.exception("Unexpected error during execution: %s", exc)
        print(f"Unexpected error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    args = parse_args()
    sys.exit(run_pipeline(args.input, args.output))