# app/calculator_memento.py

from typing import List
from app.caluclation import Calculation

class CalculatorMemento:
    """A memento that stores the state of the calculation history."""
    def __init__(self, history: List[Calculation]):
        self._history = list(history)

    def get_state(self) -> List[Calculation]:
        """Returns the stored history state."""
        return self._history

class Caretaker:
    """Manages the mementos for undo and redo operations."""
    def __init__(self):
        self._mementos = []
        self._current_index = -1

    def backup(self, memento: CalculatorMemento):
        """Saves a new memento."""
        # When a new state is saved, discard any 'future' redos
        if self._current_index < len(self._mementos) - 1:
            self._mementos = self._mementos[:self._current_index + 1]
        
        self._mementos.append(memento)
        self._current_index += 1

    def undo(self) -> CalculatorMemento:
        """Restores the previous memento."""
        if self._current_index > 0:
            self._current_index -= 1
            return self._mementos[self._current_index]
        return None

    def redo(self) -> CalculatorMemento:
        """Restores the next memento."""
        if self._current_index < len(self._mementos) - 1:
            self._current_index += 1
            return self._mementos[self._current_index]
        return None