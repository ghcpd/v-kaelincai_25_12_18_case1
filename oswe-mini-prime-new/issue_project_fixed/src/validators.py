"""
Date validation module (fixed)
Now accepts common date formats across browsers: ISO (YYYY-MM-DD), US (MM/DD/YYYY), European (DD/MM/YYYY)
"""
from datetime import datetime
from typing import Tuple


class DateValidationError(Exception):
    """Date validation error"""
    pass


def validate_birth_date(date_string: str) -> Tuple[bool, str]:
    """
    Validate birth date format and ensure reasonable range

    Accepts multiple common formats to improve cross-browser compatibility:
      - ISO 8601: YYYY-MM-DD
      - US: MM/DD/YYYY
      - European: DD/MM/YYYY

    Returns:
        (is_valid, message)
    """
    if not date_string or not isinstance(date_string, str):
        return False, "Date cannot be empty"

    date_string = date_string.strip()

    # Try multiple accepted formats
    accepted_formats = ["%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y", "%m-%d-%Y", "%d-%m-%Y"]
    parsed = None
    used_format = None

    for fmt in accepted_formats:
        try:
            parsed = datetime.strptime(date_string, fmt)
            used_format = fmt
            break
        except ValueError:
            continue

    if parsed is None:
        return False, f"Invalid date format, expected YYYY-MM-DD, MM/DD/YYYY, or DD/MM/YYYY, received: {date_string}"

    # Check if future date first (compare dates only)
    if parsed.date() > datetime.now().date():
        return False, "Birth date cannot be in the future"

    # Basic sanity checks (year bounds)
    current_year = datetime.now().year
    if parsed.year < 1900 or parsed.year > current_year:
        return False, f"Birth year must be between 1900 and {current_year}"

    # Success message (include format to aid debugging if needed)
    return True, "Date format is valid"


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
