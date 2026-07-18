def show_variables_example():
    example_string = "ManavRachna!"
    print("\nExample: Variables and strings")
    print("example_string = \"ManavRachna!\"")
    print("Printed value:", example_string)


def arithmetic_menu():
    print("\nArithmetic operations")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Back")

    while True:
        choice = input("Choose an operation (1-5): ").strip()
        if choice == "5":
            return
        if choice not in {"1", "2", "3", "4"}:
            print("Please enter 1, 2, 3, 4, or 5.")
            continue

        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Please enter valid numeric values.")
            continue

        if choice == "1":
            result = num1 + num2
            operation = "addition"
        elif choice == "2":
            result = num1 - num2
            operation = "subtraction"
        elif choice == "3":
            result = num1 * num2
            operation = "multiplication"
        else:
            if num2 == 0:
                print("Cannot divide by zero. Try again.")
                continue
            result = num1 / num2
            operation = "division"

        print(f"The result of {operation} is: {result}")


def main():
    print("Welcome to the simple Python app!")
    while True:
        print("\nMain menu")
        print("1. Show variables example")
        print("2. Run arithmetic operations")
        print("3. Exit")

        choice = input("Select an option (1-3): ").strip()
        if choice == "1":
            show_variables_example()
        elif choice == "2":
            arithmetic_menu()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose a valid option (1-3).")


if __name__ == "__main__":
    main()
