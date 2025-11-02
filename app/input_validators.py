# app/input_validators.py

from decimal import Decimal, InvalidOperation
from app.exceptions import ValidationError

def validate_numerical_input(value: str) -> Decimal:
    """Validates that the input is a valid number."""
    try:
        return Decimal(value)
    except InvalidOperation:
        raise ValidationError(f"Invalid input: '{value}' is not a valid number.")

def validate_within_range(value: Decimal, max_value: Decimal) -> None:
    """Validates that the number is within the allowed range."""
    if abs(value) > max_value:
        raise ValidationError(f"Input value {value} exceeds the maximum allowed value of {max_value}.")