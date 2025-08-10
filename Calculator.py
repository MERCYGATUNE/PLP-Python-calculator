# Basic Calculator — step-by-step friendly version

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That's not a valid number — try again.")

def get_operation():
    op_map = {
        '+': '+', 'plus': '+', 'add': '+',
        '-': '-', 'minus': '-', 'subtract': '-',
        '*': '*', 'x': '*', 'times': '*', 'multiply': '*',
        '/': '/', '÷': '/', 'divide': '/', 'div': '/'
    }
    while True:
        op_input = input("Enter operation (+, -, *, /) or word (add, divide): ").strip().lower()
        operation = op_map.get(op_input)
        if operation:
            return operation
        print("Invalid operation — try again.")

def calculate(a, b, op):
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        if b == 0:
            return "Error: division by zero"
        return a / b

def main():
    print("Welcome to the Basic Calculator!")
    while True:
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        op = get_operation()
        result = calculate(num1, num2, op)
        print(f"{num1} {op} {num2} = {result}")
        again = input("Do another calculation? (y/n): ").strip().lower()
        if again != 'y':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
