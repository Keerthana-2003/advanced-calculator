# tests/test_calculator.py

import pytest
from decimal import Decimal
from app.calculator import Calculator
from app.exceptions import OperationError
from app.history import CalculationHistory

@pytest.fixture
def calculator():
    """Pytest fixture to provide a clean Calculator instance for each test."""
    # Setup: create a new calculator instance
    calc = Calculator()
    # Teardown: clear the history singleton after each test
    yield calc
    CalculationHistory().clear()

def test_perform_calculation(calculator):
    """Test performing a valid calculation."""
    result = calculator.perform_calculation('add', Decimal('10'), Decimal('5'))
    assert result == Decimal('15')
    assert len(calculator.history.get_history()) == 1

def test_perform_invalid_calculation(calculator):
    """Test performing a calculation that results in an error."""
    with pytest.raises(OperationError, match="Error during divide operation: Cannot divide by zero."):
        calculator.perform_calculation('divide', Decimal('10'), Decimal('0'))

def test_undo_redo(calculator):
    """Test the undo and redo functionalities."""
    calculator.perform_calculation('add', Decimal('10'), Decimal('5'))
    calculator.perform_calculation('subtract', Decimal('10'), Decimal('3'))
    
    # Now the history will be exactly 2, as this test is isolated.
    assert len(calculator.history.get_history()) == 2
    
    calculator.undo()
    assert len(calculator.history.get_history()) == 1
    # Check that the last calculation is the 'add' one
    assert calculator.history.get_history()[-1].result == Decimal('15')
    
    calculator.redo()
    assert len(calculator.history.get_history()) == 2
    # Check that the last calculation is the 'subtract' one again
    assert calculator.history.get_history()[-1].result == Decimal('7')

def test_undo_at_start(calculator):
    """Test undoing when there is nothing to undo."""
    # The initial state is backed up, so we need to perform one action and undo it to test the edge case.
    calculator.perform_calculation('add', Decimal('1'), Decimal('1'))
    calculator.undo() # Back to the initial empty state
    with pytest.raises(OperationError, match="Nothing to undo."):
        calculator.undo()

def test_redo_without_undo(calculator):
    """Test redoing when no undo has been performed."""
    calculator.perform_calculation('add', Decimal('10'), Decimal('5'))
    with pytest.raises(OperationError, match="Nothing to redo."):
        calculator.redo()