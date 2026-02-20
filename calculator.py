def calculator():
    print("=== Simple Calculator ===\n")

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operation = input("Enter an operation (+, -, *, /): ").strip()

    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2
    else:
        print(f"Error: '{operation}' is not a valid operation. Please use +, -, *, or /.")
        return

    # Display as int if result is a whole number
    num1_display = int(num1) if num1.is_integer() else num1
    num2_display = int(num2) if num2.is_integer() else num2
    result_display = int(result) if isinstance(result, float) and result.is_integer() else result

    print(f"\n{num1_display} {operation} {num2_display} = {result_display}")

calculator()
