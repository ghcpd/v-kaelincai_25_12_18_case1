"""
Fixed date validation module
Accepts multiple common date formats to improve cross-browser compatibility
"""
from datetime import datetime
from typing import Tuple


class DateValidationError(Exception):
    """Date validation error"""
    pass


def validate_birth_date(date_string: str) -> Tuple[bool, str]:
    """
    Validate birth date accepting multiple common formats

    Accepted formats:
        - ISO (YYYY-MM-DD)
        - US (MM/DD/YYYY)
        - European (DD/MM/YYYY)
        - Alternative ISO (YYYY/MM/DD)
        - Alternative European (DD-MM-YYYY)

    Returns:
        (is_valid, message)
    """
    if not date_string or not isinstance(date_string, str):
        return False, "Date cannot be empty"

    # Try multiple date formats
    date_formats = [
        "%Y-%m-%d",  # ISO
        "%m/%d/%Y",  # US
        "%d/%m/%Y",  # European
        "%Y/%m/%d",  # Alternative ISO
        "%d-%m-%Y",  # Alternative European
    ]

    date_obj = None
    for fmt in date_formats:
        try:
            date_obj = datetime.strptime(date_string, fmt)
            break
        except ValueError:
            continue

    if date_obj is None:
        return False, f"Invalid date format, must be YYYY-MM-DD, MM/DD/YYYY or DD/MM/YYYY, received: {date_string}"

    # Future date check
    if date_obj > datetime.now():
        return False, "Birth date cannot be in the future"

    # Ensure reasonable year range
    current_year = datetime.now().year
    if date_obj.year < 1900 or date_obj.year > current_year:
        return False, f"Birth year must be between 1900 and {current_year}"

    return True, "Date format is valid"


def validate_registration_data(username: str, email: str, birth_date: str) -> dict:
    """
    Validate complete registration data

    Args:
        username: Username
        email: Email address
        birth_date: Birth date

    Returns:
        Validation result dictionary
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
