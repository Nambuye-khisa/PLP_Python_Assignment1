def calculator():
    """ A simple calculator program that takes two numbers and an operation as input
    and performs the calculation."""

    num1 = float(input("first number: "))
    num2 = float(input("second number: "))
    operation = input("operation (+, -, *, /): ")

    if operation == '+':
            result = num1 + num2
            print(f"{num1} + {num2} = {result}")
    elif operation == '-':
            result = num1 - num2
            print(f"{num1} - {num2} = {result}")
    elif operation == '*':
            result = num1 * num2
            print(f"{num1} * {num2} = {result}")
    elif operation == '/':
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")
    else:
            print("Invalid operation. Please enter +, -, *, or /.")
calculator()