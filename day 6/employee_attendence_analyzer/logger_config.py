"""Logging configuration for the Employee Attendance & Productivity Analyzer."""

import logging
from pathlib import Path
from typing import Union

from .config import DEFAULT_LOG_FILE


def setup_logger(
    name: str = "employee_attendance_analyzer",
    log_file: Union[str, Path] = DEFAULT_LOG_FILE,
    level: int = logging.INFO,
) -> logging.Logger:
    """Configure and return an application logger writing to file and console."""
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Avoid attaching duplicate handlers if setup_logger is called multiple times
    if logger.handlers:
        return logger

    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger