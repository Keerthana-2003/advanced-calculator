# app/operations.py

from abc import ABC, abstractmethod
import math

class Operation(ABC):
    """Abstract base class for all arithmetic operations."""
    @abstractmethod
    def execute(self, a, b):
        pass

class AddOperation(Operation):
    """Performs addition of two numbers."""
    def execute(self, a, b):
        return a + b

class SubtractOperation(Operation):
    """Performs subtraction of two numbers."""
    def execute(self, a, b):
        return a - b

class MultiplyOperation(Operation):
    """Performs multiplication of two numbers."""
    def execute(self, a, b):
        return a * b

class DivideOperation(Operation):
    """Performs division of two numbers, with a check for division by zero."""
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b

class PowerOperation(Operation):
    """Raises one number to the power of another."""
    def execute(self, a, b):
        return a ** b

class RootOperation(Operation):
    """Calculates the nth root of a number."""
    def execute(self, a, b):
        if a < 0 and b % 2 == 0:
            raise ValueError("Cannot calculate an even root of a negative number.")
        return a ** (1/b)

class ModulusOperation(Operation):
    """Computes the remainder of the division of two numbers."""
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Cannot perform modulus with a divisor of zero.")
        return a % b

class IntegerDivisionOperation(Operation):
    """Performs division that results in an integer quotient."""
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a // b

class PercentageOperation(Operation):
    """Calculates the percentage of one number with respect to another."""
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Cannot calculate percentage with a base of zero.")
        return (a / b) * 100

class AbsoluteDifferenceOperation(Operation):
    """Calculates the absolute difference between two numbers."""
    def execute(self, a, b):
        return abs(a - b)

class OperationFactory:
    """Factory for creating operation instances."""
    operations = {
        'add': AddOperation,
        'subtract': SubtractOperation,
        'multiply': MultiplyOperation,
        'divide': DivideOperation,
        'power': PowerOperation,
        'root': RootOperation,
        'modulus': ModulusOperation,
        'int_divide': IntegerDivisionOperation,
        'percent': PercentageOperation,
        'abs_diff': AbsoluteDifferenceOperation,
    }

    @staticmethod
    def create_operation(op_name: str) -> Operation:
        """Creates an operation instance based on the operation name."""
        operation = OperationFactory.operations.get(op_name)
        if not operation:
            raise ValueError(f"Unknown operation: {op_name}")
        return operation()