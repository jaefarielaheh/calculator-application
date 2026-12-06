from calculator import Calculator

calculator = Calculator()

while True:

    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "5":
        print("Goodbye!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid option!")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

    except ValueError:
        print("Please enter valid numbers!")
        continue

    if choice == "1":
        result = calculator.add(num1, num2)

    elif choice == "2":
        result = calculator.subtract(num1, num2)

    elif choice == "3":
        result = calculator.multiply(num1, num2)

    elif choice == "4":
        result = calculator.divide(num1, num2)

        if result is None:
            print("Cannot divide by zero!")
            continue

    print("Result:", result)