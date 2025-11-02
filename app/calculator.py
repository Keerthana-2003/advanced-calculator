# app/calculator.py

from decimal import Decimal, getcontext
import pandas as pd
from app.operations import OperationFactory
from app.caluclation import Calculation
from app.history import CalculationHistory
from app.calculator_memento import CalculatorMemento, Caretaker
from app.logger import Logger
from app.calculator_config import CalculatorConfig
from app.input_validators import validate_numerical_input, validate_within_range
from app.exceptions import ValidationError, OperationError

class Subject:
    """The subject in the Observer pattern."""
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def notify(self, calculation: Calculation):
        for observer in self._observers:
            observer.update(calculation)

class LoggingObserver:
    """Observer that logs calculations."""
    def __init__(self, logger):
        self.logger = logger

    def update(self, calculation: Calculation):
        self.logger.info(f"New calculation: {calculation}")

class AutoSaveObserver:
    """Observer that auto-saves history to a CSV file."""
    def __init__(self, history: CalculationHistory, file_path: str):
        self.history = history
        self.file_path = file_path

    def update(self, calculation: Calculation):
        self.history.save_to_csv(self.file_path)

class Calculator(Subject):
    """The main calculator class that performs calculations and manages history."""
    
    def __init__(self):
        super().__init__()
        self.config = CalculatorConfig()
        getcontext().prec = self.config.precision
        self.history = CalculationHistory()
        self.caretaker = Caretaker()
        self.logger = Logger.get_logger(log_dir=self.config.log_dir)
        
        # Register observers
        self.attach(LoggingObserver(self.logger))
        if self.config.auto_save:
            history_file = f"{self.config.history_dir}/history.csv"
            self.attach(AutoSaveObserver(self.history, history_file))

        # Initial backup for undo/redo
        self._backup_state()

    def _backup_state(self):
        """Creates a memento of the current history and backs it up."""
        memento = CalculatorMemento(self.history.get_history())
        self.caretaker.backup(memento)

    def perform_calculation(self, op_name: str, a: Decimal, b: Decimal):
        """Performs a calculation and notifies observers."""
        try:
            validate_within_range(a, Decimal(self.config.max_input_value))
            validate_within_range(b, Decimal(self.config.max_input_value))
            
            operation = OperationFactory.create_operation(op_name)
            calculation = Calculation(a, b, operation)
            self.history.add_calculation(calculation)
            self.notify(calculation)
            self._backup_state()
            return calculation.result
        except (ValueError, ValidationError) as e:
            raise OperationError(f"Error during {op_name} operation: {e}")

    def undo(self):
        """Undoes the last calculation."""
        memento = self.caretaker.undo()
        if memento:
            self.history.history = memento.get_state()
        else:
            raise OperationError("Nothing to undo.")

    def redo(self):
        """Redoes the last undone calculation."""
        memento = self.caretaker.redo()
        if memento:
            self.history.history = memento.get_state()
        else:
            raise OperationError("Nothing to redo.")

    def run(self):
        """Runs the command-line interface (REPL) for the calculator."""
        print("Welcome to the Calculator!")
        print("Enter 'help' for a list of commands.")
        
        while True:
            command_input = input(">>> ").strip().lower().split()
            command = command_input[0]
            args = command_input[1:]

            if command == 'exit':
                print("Exiting calculator...")
                break
            
            elif command == 'help':
                self._print_help()

            elif command in ['add', 'subtract', 'multiply', 'divide', 'power', 'root', 'modulus', 'int_divide', 'percent', 'abs_diff']:
                if len(args) != 2:
                    print("Error: This operation requires two numerical inputs.")
                    continue
                try:
                    a = validate_numerical_input(args[0])
                    b = validate_numerical_input(args[1])
                    result = self.perform_calculation(command, a, b)
                    print(f"Result: {result}")
                except (OperationError, ValidationError) as e:
                    print(f"Error: {e}")

            elif command == 'history':
                for calc in self.history.get_history():
                    print(calc)

            elif command == 'clear':
                self.history.clear()
                self._backup_state()
                print("History cleared.")

            elif command == 'undo':
                try:
                    self.undo()
                    print("Last calculation undone.")
                except OperationError as e:
                    print(f"Error: {e}")

            elif command == 'redo':
                try:
                    self.redo()
                    print("Last calculation redone.")
                except OperationError as e:
                    print(f"Error: {e}")

            elif command == 'save':
                file_path = f"{self.config.history_dir}/history.csv"
                self.history.save_to_csv(file_path)
                print(f"History saved to {file_path}")

            elif command == 'load':
                file_path = f"{self.config.history_dir}/history.csv"
                try:
                    self.history.load_from_csv(file_path)
                    self._backup_state()
                    print(f"History loaded from {file_path}")
                except IOError as e:
                    print(f"Error: {e}")

            else:
                print("Unknown command. Type 'help' for a list of commands.")

    def _print_help(self):
        """Prints the help menu."""
        print("\nAvailable commands:")
        print("  add <n1> <n2>          - Addition")
        print("  subtract <n1> <n2>     - Subtraction")
        print("  multiply <n1> <n2>     - Multiplication")
        print("  divide <n1> <n2>       - Division")
        print("  power <base> <exp>     - Power (base^exp)")
        print("  root <num> <n>         - Nth root of a number")
        print("  modulus <n1> <n2>      - Modulus (remainder)")
        print("  int_divide <n1> <n2>   - Integer Division")
        print("  percent <val> <total>  - Percentage (val/total * 100)")
        print("  abs_diff <n1> <n2>     - Absolute Difference")
        print("  history                - Show calculation history")
        print("  clear                  - Clear history")
        print("  undo                   - Undo last calculation")
        print("  redo                   - Redo last undone calculation")
        print("  save                   - Manually save history to CSV")
        print("  load                   - Load history from CSV")
        print("  help                   - Display this help menu")
        print("  exit                   - Exit the application\n")

if __name__ == '__main__':  # pragma: no cover
    calculator = Calculator()
    calculator.run()