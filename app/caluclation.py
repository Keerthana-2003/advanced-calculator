# app/calculation.py

import datetime
from decimal import Decimal, getcontext
from app.operations import Operation

class Calculation:
    """Represents a single calculation with operands, operation, and result."""

    def __init__(self, operand1: Decimal, operand2: Decimal, operation: Operation):
        self.operand1 = operand1
        self.operand2 = operand2
        self.operation = operation
        self.result = self.execute()
        self.timestamp = datetime.datetime.now()

    def execute(self) -> Decimal:
        """Executes the calculation and returns the result."""
        return self.operation.execute(self.operand1, self.operand2)

    def __repr__(self):
        """Provides a string representation of the calculation."""
        return f"Calculation({self.operand1}, {self.operand2}, {self.operation.__class__.__name__}, Result: {self.result})"