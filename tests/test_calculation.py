# tests/test_calculation.py

from decimal import Decimal
import pytest
from app.caluclation import Calculation
from app.operations import AddOperation

def test_calculation_creation():
    """Test the creation of a Calculation instance."""
    add_op = AddOperation()
    calc = Calculation(Decimal('10'), Decimal('5'), add_op)
    assert calc.operand1 == Decimal('10')
    assert calc.operand2 == Decimal('5')
    assert isinstance(calc.operation, AddOperation)
    assert calc.result == Decimal('15')
    assert repr(calc) == "Calculation(10, 5, AddOperation, Result: 15)"