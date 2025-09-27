def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_operator(prompt):
    while True:
        op = input(prompt).strip()
        if op in ('+', '-', '*', '/', '%'):
            return op
        print("Invalid operator. Please choose from +, -, *, /, %.")

def calculate(num1, num2, op):
    if op == '+':
        return num1 + num2
    elif op == '-':
        return num1 - num2
    elif op == '*':
        return num1 * num2
    elif op == '/':
        if num2 == 0:
            return "Error: Division by zero."
        return num1 / num2
    elif op == '%':
        if num2 == 0:
            return "Error: Modulo by zero."
        return num1 % num2

def main():
    print("=== Basic Python Calculator ===")
    num1 = get_number("Enter the first number: ")
    op = get_operator("Enter an operator (+, -, *, /, %): ")
    num2 = get_number("Enter the second number: ")

    result = calculate(num1, num2, op)
    print(f"The result of {num1} {op} {num2} is: {result}")

if __name__ == "__main__":
    main()
