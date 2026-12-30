"""Date utility functions for the Student Attendance Management System."""

from datetime import date, datetime


def format_date(value: date | datetime | str, fmt: str = "%Y-%m-%d") -> str:
    """Format a date, datetime, or ISO date string using the given format."""
    if isinstance(value, str):
        parsed = datetime.strptime(value, "%Y-%m-%d").date()
        return parsed.strftime(fmt)
    if isinstance(value, (date, datetime)):
        return value.strftime(fmt)
    raise TypeError(f"Unsupported date value type: {type(value).__name__}")


def is_weekend(value: date | datetime | str) -> bool:
    """Return True if the given date falls on Saturday or Sunday."""
    if isinstance(value, str):
        dt = datetime.strptime(value, "%Y-%m-%d").date()
    elif isinstance(value, datetime):
        dt = value.date()
    elif isinstance(value, date):
        dt = value
    else:
        raise TypeError(f"Unsupported date value type: {type(value).__name__}")
    return dt.weekday() >= 5


def is_valid_date(value: str, fmt: str = "%Y-%m-%d") -> bool:
    """Return True if the string represents a valid date in the given format."""
    if not isinstance(value, str):
        return False
    try:
        datetime.strptime(value, fmt)
        return True
    except ValueError:
        return False


def days_between(start: date | str, end: date | str) -> int:
    """Return the signed number of days from start to end."""
    start_date = datetime.strptime(start, "%Y-%m-%d").date() if isinstance(start, str) else start
    end_date = datetime.strptime(end, "%Y-%m-%d").date() if isinstance(end, str) else end
    return (end_date - start_date).days
