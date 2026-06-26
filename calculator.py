def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

OPERATIONS = {
    "1": ("Addition", add, "+"),
    "2": ("Subtraction", subtract, "-"),
    "3": ("Multiplication", multiply, "*"),
    "4": ("Division", divide, "/"),
}

def get_number(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")

def main():
    print("=== Python Calculator ===")
    print("Operations: 1) Add  2) Subtract  3) Multiply  4) Divide  5) Quit")

    while True:
        choice = input("\nChoose an operation (1-5): ").strip()

        if choice == "5" or choice.lower() in ("q", "quit", "exit"):
            print("Goodbye!")
            break

        if choice not in OPERATIONS:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")
            continue

        name, func, symbol = OPERATIONS[choice]
        a = get_number("Enter the first number: ")
        b = get_number("Enter the second number: ")

        try:
            result = func(a, b)
            print(f"Total: {a} {symbol} {b} = {result}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()