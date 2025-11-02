# app/history.py

import pandas as pd
from typing import List
from app.caluclation import Calculation
from app.operations import OperationFactory

class CalculationHistory:
    """Manages the history of calculations."""
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(CalculationHistory, cls).__new__(cls, *args, **kwargs)
        return cls._instance

    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.history: List[Calculation] = []
            self.initialized = True

    def add_calculation(self, calculation: Calculation):
        """Adds a new calculation to the history."""
        self.history.append(calculation)

    def get_history(self) -> List[Calculation]:
        """Returns the entire calculation history."""
        return self.history

    def clear(self):
        """Clears the calculation history."""
        self.history.clear()

    def save_to_csv(self, file_path):
        """Saves the calculation history to a CSV file."""
        if not self.history:
            return
        
        records = [{
            'operation': calc.operation.__class__.__name__.replace("Operation", "").lower(),
            'operand1': calc.operand1,
            'operand2': calc.operand2,
            'result': calc.result,
            'timestamp': calc.timestamp
        } for calc in self.history]

        df = pd.DataFrame(records)
        df.to_csv(file_path, index=False)

    def load_from_csv(self, file_path):
        """Loads the calculation history from a CSV file."""
        try:
            df = pd.read_csv(file_path)
            self.history.clear()
            for _, row in df.iterrows():
                op_name = row['operation']
                operation = OperationFactory.create_operation(op_name)
                calc = Calculation(row['operand1'], row['operand2'], operation)
                self.history.append(calc)
        except FileNotFoundError:
            # Handle the case where the file does not exist
            pass
        except Exception as e:
            # Handle other potential errors, such as a malformed CSV
            raise IOError(f"Error loading history from {file_path}: {e}")