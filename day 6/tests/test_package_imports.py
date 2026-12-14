"""Tests verifying package structure and __init__.py public exports."""

import employee_attendence_analyzer as analyzer
from employee_attendence_analyzer import (
    calculate_employee_summary,
    display_console_summary,
    generate_reports,
    identify_exceptions,
    load_attendance_file,
    validate_attendance,
)


def test_package_exports_are_callable():
    exported_functions = [
        load_attendance_file,
        validate_attendance,
        calculate_employee_summary,
        identify_exceptions,
        generate_reports,
        display_console_summary,
    ]
    for fn in exported_functions:
        assert callable(fn)


def test_package_alias_access():
    assert analyzer.load_attendance_file is load_attendance_file
    assert analyzer.validate_attendance is validate_attendance
    assert analyzer.calculate_employee_summary is calculate_employee_summary
    assert analyzer.identify_exceptions is identify_exceptions
    assert analyzer.generate_reports is generate_reports