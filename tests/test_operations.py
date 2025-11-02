# tests/test_operations.py

import pytest
from decimal import Decimal
from app.operations import OperationFactory, AddOperation, SubtractOperation, MultiplyOperation, DivideOperation, PowerOperation, RootOperation, ModulusOperation, IntegerDivisionOperation, PercentageOperation, AbsoluteDifferenceOperation

def test_operation_factory():
    """Test the operation factory for creating operation instances."""
    assert isinstance(OperationFactory.create_operation('add'), AddOperation)
    assert isinstance(OperationFactory.create_operation('subtract'), SubtractOperation)
    assert isinstance(OperationFactory.create_operation('multiply'), MultiplyOperation)
    assert isinstance(OperationFactory.create_operation('divide'), DivideOperation)
    
    with pytest.raises(ValueError, match="Unknown operation: non_existent"):
        OperationFactory.create_operation('non_existent')

@pytest.mark.parametrize("op_name, a, b, expected", [
    ('add', Decimal('10'), Decimal('5'), Decimal('15')),
    ('subtract', Decimal('10'), Decimal('5'), Decimal('5')),
    ('multiply', Decimal('10'), Decimal('5'), Decimal('50')),
    ('divide', Decimal('10'), Decimal('5'), Decimal('2')),
    ('power', Decimal('2'), Decimal('3'), Decimal('8')),
    ('root', Decimal('8'), Decimal('3'), Decimal('2')),
    ('modulus', Decimal('10'), Decimal('3'), Decimal('1')),
    ('int_divide', Decimal('10'), Decimal('3'), Decimal('3')),
    ('percent', Decimal('50'), Decimal('200'), Decimal('25')),
    ('abs_diff', Decimal('5'), Decimal('10'), Decimal('5')),
])
def test_operations(op_name, a, b, expected):
    """Test various arithmetic operations with valid inputs."""
    operation = OperationFactory.create_operation(op_name)
    assert operation.execute(a, b) == expected

def test_divide_by_zero():
    """Test division by zero to ensure it raises a ValueError."""
    divide_op = OperationFactory.create_operation('divide')
    with pytest.raises(ValueError, match="Cannot divide by zero."):
        divide_op.execute(Decimal('10'), Decimal('0'))

def test_modulus_by_zero():
    """Test modulus by zero to ensure it raises a ValueError."""
    modulus_op = OperationFactory.create_operation('modulus')
    with pytest.raises(ValueError, match="Cannot perform modulus with a divisor of zero."):
        modulus_op.execute(Decimal('10'), Decimal('0'))

def test_even_root_of_negative_number():
    """Test calculating an even root of a negative number."""
    root_op = OperationFactory.create_operation('root')
    with pytest.raises(ValueError, match="Cannot calculate an even root of a negative number."):
        root_op.execute(Decimal('-4'), Decimal('2'))