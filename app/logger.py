# app/logger.py

import logging
import os

class Logger:
    """A custom logger for the calculator application."""
    _logger = None

    @staticmethod
    def get_logger(log_file='calculator.log', log_dir='logs'):
        """Initializes and returns a logger instance."""
        if Logger._logger is None:
            if not os.path.exists(log_dir):
                os.makedirs(log_dir)
            
            log_path = os.path.join(log_dir, log_file)
            
            Logger._logger = logging.getLogger("CalculatorApp")
            Logger._logger.setLevel(logging.INFO)
            
            # Create a file handler
            handler = logging.FileHandler(log_path)
            handler.setLevel(logging.INFO)
            
            # Create a logging format
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            handler.setFormatter(formatter)
            
            # Add the handlers to the logger
            Logger._logger.addHandler(handler)
            
        return Logger._logger