"""Module for loading and normalizing raw attendance files (CSV and XLSX)."""

from datetime import date, datetime, time
from pathlib import Path
from typing import Union

import pandas as pd

from .config import OPTIONAL_COLUMNS, REQUIRED_COLUMNS, SUPPORTED_EXTENSIONS
from .logger_config import setup_logger

logger = setup_logger()


def _normalize_cell_value(value: object) -> str:
    """Convert raw CSV/Excel cell objects cleanly into stripped strings."""
    if pd.isna(value) or value is None:
        return ""
    if isinstance(value, datetime):
        # Preserve time if present and non-midnight, otherwise format as date
        if value.hour == 0 and value.minute == 0 and value.second == 0:
            return value.strftime("%Y-%m-%d")
        return value.strftime("%H:%M:%S")
    if isinstance(value, date):
        return value.strftime("%Y-%m-%d")
    if isinstance(value, time):
        return value.strftime("%H:%M:%S")
    return str(value).strip()


def load_attendance_file(file_path: Union[str, Path]) -> pd.DataFrame:
    """Load attendance records from a CSV or XLSX file and verify schema."""
    path = Path(file_path)
    logger.info("Attempting to load attendance file: %s", path)

    if not path.exists() or not path.is_file():
        logger.error("Input file not found: %s", path)
        raise FileNotFoundError(f"Attendance file not found: {path}")

    extension = path.suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        logger.error("Unsupported file format '%s' for file: %s", extension, path)
        raise ValueError(
            f"Unsupported file format '{extension}'. Supported formats: {sorted(SUPPORTED_EXTENSIONS)}"
        )

    try:
        if extension == ".csv":
            df = pd.read_csv(path, dtype=str, keep_default_na=False)
        else:
            df = pd.read_excel(path, engine="openpyxl", dtype=object)
    except Exception as exc:
        logger.error("Failed to read file '%s': %s", path, exc)
        raise ValueError(f"Error reading attendance file '{path}': {exc}") from exc

    if df.empty and len(df.columns) == 0:
        logger.error("Attendance file is completely empty: %s", path)
        raise ValueError(f"Attendance file is empty: {path}")

    # Normalize column headers
    df.columns = [str(col).strip().lower() for col in df.columns]

    # Verify required columns exist
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        logger.error("Missing required columns in '%s': %s", path, missing_columns)
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")

    # Ensure optional columns exist so downstream modules have a consistent schema
    for opt_col in OPTIONAL_COLUMNS:
        if opt_col not in df.columns:
            logger.info("Optional column '%s' not found; initializing as empty.", opt_col)
            df[opt_col] = ""

    # Normalize all cell values to clean strings
    for col in df.columns:
        df[col] = df[col].apply(_normalize_cell_value)

    ordered_cols = REQUIRED_COLUMNS + OPTIONAL_COLUMNS + [
        c for c in df.columns if c not in REQUIRED_COLUMNS + OPTIONAL_COLUMNS
    ]
    df = df[ordered_cols]

    logger.info("Successfully loaded %d raw records from %s", len(df), path)
    return df