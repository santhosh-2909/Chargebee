# Calc.py — Calculator Module
# Chargebee Python Training

import math

# ============================================================
# Basic Operations
# ============================================================

def add(a, b):
    """Return sum of a and b."""
    return a + b

def subtract(a, b):
    """Return difference of a and b."""
    return a - b

def multiply(a, b):
    """Return product of a and b."""
    return a * b

def divide(a, b):
    """Return quotient of a divided by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

def modulus(a, b):
    """Return remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a % b

def power(a, b):
    """Return a raised to the power b."""
    return a ** b

def square_root(a):
    """Return square root of a."""
    if a < 0:
        raise ValueError("Cannot find square root of a negative number!")
    return math.sqrt(a)

def floor_divide(a, b):
    """Return integer division of a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a // b

# ============================================================
# History Tracker
# ============================================================

history = []

def add_to_history(expression, result):
    history.append(f"{expression} = {result}")

def show_history():
    if not history:
        print("  No calculations yet.")
    else:
        print("  Calculation History:")
        for i, entry in enumerate(history, 1):
            print(f"    {i}. {entry}")

def clear_history():
    history.clear()
    print("  History cleared.")

# ============================================================
# Calculator UI
# ============================================================

def show_menu():
    print("\n" + "=" * 40)
    print("       PYTHON CALCULATOR")
    print("=" * 40)
    print("  Operations:")
    print("  1. Addition       (+)")
    print("  2. Subtraction    (-)")
    print("  3. Multiplication (*)")
    print("  4. Division       (/)")
    print("  5. Modulus        (%)")
    print("  6. Power          (^)")
    print("  7. Square Root    (√)")
    print("  8. Floor Division (//)")
    print("-" * 40)
    print("  H. Show History")
    print("  C. Clear History")
    print("  Q. Quit")
    print("=" * 40)

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠ Please enter a valid number.")

def calculator():
    print("\nWelcome to the Python Calculator!")
    print("Chargebee Python Training — Day 1")

    while True:
        show_menu()
        choice = input("\n  Enter your choice: ").strip().upper()

        if choice == "Q":
            print("\n  Goodbye! Happy Calculating! 👋")
            break

        elif choice == "H":
            show_history()
            continue

        elif choice == "C":
            clear_history()
            continue

        elif choice in ["1", "+", "ADD"]:
            a = get_number("  Enter first number: ")
            b = get_number("  Enter second number: ")
            result = add(a, b)
            expr = f"{a} + {b}"

        elif choice in ["2", "-", "SUB"]:
            a = get_number("  Enter first number: ")
            b = get_number("  Enter second number: ")
            result = subtract(a, b)
            expr = f"{a} - {b}"

        elif choice in ["3", "*", "MUL"]:
            a = get_number("  Enter first number: ")
            b = get_number("  Enter second number: ")
            result = multiply(a, b)
            expr = f"{a} * {b}"

        elif choice in ["4", "/", "DIV"]:
            a = get_number("  Enter first number: ")
            b = get_number("  Enter second number: ")
            try:
                result = divide(a, b)
                expr = f"{a} / {b}"
            except ValueError as e:
                print(f"  ❌ Error: {e}")
                continue

        elif choice in ["5", "%", "MOD"]:
            a = get_number("  Enter first number: ")
            b = get_number("  Enter second number: ")
            try:
                result = modulus(a, b)
                expr = f"{a} % {b}"
            except ValueError as e:
                print(f"  ❌ Error: {e}")
                continue

        elif choice in ["6", "^", "POW"]:
            a = get_number("  Enter base number: ")
            b = get_number("  Enter exponent: ")
            result = power(a, b)
            expr = f"{a} ^ {b}"

        elif choice in ["7", "SQRT", "√"]:
            a = get_number("  Enter number: ")
            try:
                result = square_root(a)
                expr = f"√{a}"
            except ValueError as e:
                print(f"  ❌ Error: {e}")
                continue

        elif choice in ["8", "//", "FDIV"]:
            a = get_number("  Enter first number: ")
            b = get_number("  Enter second number: ")
            try:
                result = floor_divide(a, b)
                expr = f"{a} // {b}"
            except ValueError as e:
                print(f"  ❌ Error: {e}")
                continue

        else:
            print("  ⚠ Invalid choice. Please try again.")
            continue

        # Display result
        if isinstance(result, float) and result == int(result):
            display_result = int(result)
        else:
            display_result = round(result, 6)

        print(f"\n  ✅ Result: {expr} = {display_result}")
        add_to_history(expr, display_result)

        again = input("\n  Calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("\n  Goodbye! Happy Calculating! 👋")
            show_history()
            break


# ============================================================
# Run standalone tests (without user input)
# ============================================================

def run_tests():
    print("=== Calculator Module Tests ===\n")
    tests = [
        ("10 + 5",        add(10, 5),          15),
        ("20 - 8",        subtract(20, 8),      12),
        ("6 * 7",         multiply(6, 7),       42),
        ("15 / 4",        divide(15, 4),        3.75),
        ("17 % 5",        modulus(17, 5),       2),
        ("2 ^ 10",        power(2, 10),         1024),
        ("√144",          square_root(144),     12.0),
        ("17 // 5",       floor_divide(17, 5),  3),
    ]

    passed = 0
    for expr, got, expected in tests:
        status = "✅ PASS" if got == expected else "❌ FAIL"
        print(f"  {status}  {expr:<12} = {got}")
        if got == expected:
            passed += 1

    print(f"\n  {passed}/{len(tests)} tests passed.")

    # Test error handling
    print("\n=== Error Handling Tests ===")
    try:
        divide(10, 0)
    except ValueError as e:
        print(f"  ✅ Caught: {e}")

    try:
        square_root(-9)
    except ValueError as e:
        print(f"  ✅ Caught: {e}")


# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_tests()
    else:
        # Run tests first, then launch interactive calculator
        run_tests()
        print()
        calculator()
