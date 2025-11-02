# app/calculator_config.py

import os
from dotenv import load_dotenv

class CalculatorConfig:
    """Manages configuration settings for the calculator application."""
    
    def __init__(self):
        load_dotenv()
        self.log_dir = os.getenv('CALCULATOR_LOG_DIR', 'logs')
        self.history_dir = os.getenv('CALCULATOR_HISTORY_DIR', 'history')
        self.max_history_size = int(os.getenv('CALCULATOR_MAX_HISTORY_SIZE', '100'))
        self.auto_save = os.getenv('CALCULATOR_AUTO_SAVE', 'true').lower() in ('true', '1', 't')
        self.precision = int(os.getenv('CALCULATOR_PRECISION', '10'))
        self.max_input_value = int(os.getenv('CALCULATOR_MAX_INPUT_VALUE', '1000000000'))
        self.default_encoding = os.getenv('CALCULATOR_DEFAULT_ENCODING', 'utf-8')

        self._create_dirs()

    def _create_dirs(self):
        """Creates the log and history directories if they don't exist."""
        os.makedirs(self.log_dir, exist_ok=True)
        os.makedirs(self.history_dir, exist_ok=True)