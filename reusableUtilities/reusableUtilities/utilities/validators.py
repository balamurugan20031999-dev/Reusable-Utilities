# core/utils/validators.py

import re
from django.core.exceptions import ValidationError


EMAIL_REGEX = r"^[\w\.-]+@[\w\.-]+\.\w+$"


def validate_email(email: str) -> None:
    """
    Validates email format.
    Raises ValidationError if invalid.
    """
    if not email:
        raise ValidationError("Email is required")

    if not re.match(EMAIL_REGEX, email):
        raise ValidationError("Invalid email format")


def validate_password(password: str, min_length: int = 8) -> None:
    """
    Validates password rules.
    """
    if not password:
        raise ValidationError("Password is required")

    if len(password) < min_length:
        raise ValidationError(
            f"Password must be at least {min_length} characters long"
        )
