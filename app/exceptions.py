# app/exceptions.py

class OperationError(Exception):
    """Custom exception for errors during an arithmetic operation."""
    pass

class ValidationError(Exception):
    """Custom exception for input validation errors."""
    pass

class InsufficientOperandsError(ValidationError):
    """Custom exception for when an operation requires more operands than are available."""
    pass