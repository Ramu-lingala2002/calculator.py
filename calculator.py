# calculator.py
"""Simple command-line calculator supporting +, -, *, /.
Uses functions for each operation, asks user via input(), loops until exit.
"""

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

def get_number(prompt):
    """Keep asking until the user provides a valid number (int or float)."""
    while True:
        s = input(prompt).strip()
        if s.lower() in ("q", "quit", "exit"):
            raise KeyboardInterrupt  # allow quick exit while entering numbers
        try:
            # support integers and floats
            if "." in s or "e" in s.lower():
                return float(s)
            return int(s)
        except ValueError:
            print("Invalid number. Type a numeric value (or 'q' to quit).")

def print_menu():
    print("\n=== Calculator ===")
    print("1) Add (+)")
    print("2) Subtract (-)")
    print("3) Multiply (*)")
    print("4) Divide (/)")
    print("5) Exit")

def main():
    print("Welcome! Simple CLI calculator. Type '5' to exit at the menu.")
    try:
        while True:
            print_menu()
            choice = input("Choose an option (1-5): ").strip()
            if choice == "5" or choice.lower() in ("exit", "q", "quit"):
                print("Goodbye!")
                break

            if choice not in ("1", "2", "3", "4"):
                print("Please choose a valid option (1-5).")
                continue

            try:
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")
            except KeyboardInterrupt:
                # user typed q/quit while entering number -> back to menu
                print("\nReturning to menu.")
                continue

            try:
                if choice == "1":
                    result = add(a, b)
                    op = "+"
                elif choice == "2":
                    result = subtract(a, b)
                    op = "-"
                elif choice == "3":
                    result = multiply(a, b)
                    op = "*"
                elif choice == "4":
                    result = divide(a, b)
                    op = "/"
                # print result with minimal trailing zeros
                if isinstance(result, float):
                    # show up to 10 decimal places but trim trailing zeros
                    out = ("{:.10f}".format(result)).rstrip("0").rstrip(".")
                else:
                    out = str(result)
                print(f"\n{a} {op} {b} = {out}\n")
            except ZeroDivisionError as e:
                print("Error:", e)
            except Exception as e:
                print("Unexpected error:", e)

    except KeyboardInterrupt:
        print("\nInterrupted. Exiting...")

if __name__ == "__main__":
    main()