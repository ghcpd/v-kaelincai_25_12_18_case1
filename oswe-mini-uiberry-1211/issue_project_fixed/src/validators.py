"""
Date validation module - FIXED
Now accepts ISO 8601 (YYYY-MM-DD), US (MM/DD/YYYY) and European (DD/MM/YYYY) formats.
"""
from datetime import datetime
from typing import Tuple


class DateValidationError(Exception):
    """Date validation error"""
    pass


# Supported formats in order of precedence. We try ISO first (most common from modern browsers),
# then US and European to accommodate Safari/Firefox inputs.
_SUPPORTED_DATE_FORMATS = [
    ("%Y-%m-%d", "YYYY-MM-DD"),  # ISO
    ("%m/%d/%Y", "MM/DD/YYYY"),  # US
    ("%d/%m/%Y", "DD/MM/YYYY"),  # European
]


def _try_parse_date(date_string: str):
    """Attempt to parse date_string using supported formats.

    Returns tuple (datetime_obj, used_format_str) or (None, None) on failure.
    """
    for fmt, label in _SUPPORTED_DATE_FORMATS:
        try:
            dt = datetime.strptime(date_string, fmt)
            return dt, label
        except ValueError:
            continue
    return None, None


def validate_birth_date(date_string: str) -> Tuple[bool, str]:
    """
    Validate birth date format and basic semantics.

    Accepts multiple common formats to improve cross-browser compatibility.

    Returns (is_valid, message) where message is either an error message or a success note.
    """
    if not date_string or not isinstance(date_string, str):
        return False, "Date cannot be empty"

    # Try parsing with multiple common formats
    date_obj, used_label = _try_parse_date(date_string)
    if date_obj is None:
        # Keep error message generic but helpful and mention accepted formats
        accepted_formats = ", ".join(label for _, label in _SUPPORTED_DATE_FORMATS)
        return False, f"Invalid date format, accepted formats: {accepted_formats}, received: {date_string}"

    # Check if date is in the future first (we want a clear 'future' message)
    if date_obj.date() > datetime.now().date():
        return False, "Birth date cannot be in the future"

    # Then check reasonable year range (very old dates are invalid)
    current_year = datetime.now().year
    if date_obj.year < 1900 or date_obj.year > current_year:
        return False, f"Birth year must be between 1900 and {current_year}"

    return True, f"Date format is valid (parsed as {used_label})"


def validate_registration_data(username: str, email: str, birth_date: str) -> dict:
    """
    Validate complete registration data
    """
    errors = []

    # Validate username
    if not username or len(username) < 3:
        errors.append("Username must be at least 3 characters")

    # Validate email
    if not email or "@" not in email:
        errors.append("Invalid email format")

    # Validate birth date
    is_valid, message = validate_birth_date(birth_date)
    if not is_valid:
        errors.append(message)

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }
