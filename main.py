# main.py

from app.calculator import Calculator

def main():
    """
    Initializes and runs the calculator application.
    This function serves as the main entry point.
    """
    calculator = Calculator()
    calculator.run()

if __name__ == "__main__":
    main()