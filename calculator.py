def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def calculator():
    print("=" * 35)
    print("        SIMPLE CALCULATOR")
    print("=" * 35)

    while True:
        try:
            num1 = float(input("\nEnter first number  : "))
            num2 = float(input("Enter second number : "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        print("\nSelect operation:")
        print("  1. Addition       (+)")
        print("  2. Subtraction    (-)")
        print("  3. Multiplication (*)")
        print("  4. Division       (/)")

        choice = input("\nEnter choice (1/2/3/4): ").strip()

        operations = {
            "1": (add,      "+"),
            "2": (subtract, "-"),
            "3": (multiply, "*"),
            "4": (divide,   "/"),
        }

        if choice not in operations:
            print("Invalid choice. Please select 1, 2, 3, or 4.")
            continue

        func, symbol = operations[choice]
        result = func(num1, num2)

        print(f"\n  Result: {num1} {symbol} {num2} = {result}")

        again = input("\nDo you want to perform another calculation? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nThank you for using the calculator. Goodbye!")
            break

calculator()
