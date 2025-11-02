# Advanced Calculator Application

## Project Description

This is an advanced command-line calculator application built with Python. It supports a variety of arithmetic operations, manages calculation history with undo/redo functionality, and includes features like configuration management, logging, and data persistence. The project is designed with a modular structure, following best practices and design patterns such as the Factory, Memento, and Observer patterns.

### Features

-   **Additional Arithmetic Operations**: Power, Root, Modulus, Integer Division, Percentage, and Absolute Difference.
-   **History Management**: Undo and redo functionalities for calculations.
-   **Observer Pattern**: For logging and auto-saving calculation history.
-   **Configuration Management**: Using a `.env` file for easy configuration.
-   **Error Handling**: Robust error handling with custom exceptions.
-   **Command-Line Interface (REPL)**: A user-friendly interface for interacting with the calculator.
-   **Unit Testing**: Comprehensive unit tests with `pytest` and `pytest-cov`.
-   **Data Persistence**: Save and load calculation history to/from CSV files using `pandas`.
-   **Continuous Integration**: GitHub Actions workflow to automate testing and coverage checks.

## Installation Instructions

1.  **Clone the Repository**

    ```bash
    git clone <your-repository-url>
    cd project_root
    ```

2.  **Create and Activate a Virtual Environment**

    -   **On macOS and Linux:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

    -   **On Windows:**
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```

3.  **Install Dependencies**

    Ensure you have all the necessary packages by installing them from `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration Setup

The application uses a `.env` file to manage configuration settings. Create a file named `.env` in the project's root directory and add the following environment variables:

```env
# .env

# Directories for logs and history
CALCULATOR_LOG_DIR=logs
CALCULATOR_HISTORY_DIR=history

# Maximum number of history entries
CALCULATOR_MAX_HISTORY_SIZE=100

# Enable or disable auto-saving of history (true/false)
CALCULATOR_AUTO_SAVE=true

# Number of decimal places for calculations
CALCULATOR_PRECISION=10

# Maximum allowed input value
CALCULATOR_MAX_INPUT_VALUE=1000000000

# Default encoding for file operations
CALCULATOR_DEFAULT_ENCODING=utf-8