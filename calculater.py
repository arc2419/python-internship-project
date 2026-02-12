'''
while True:
    operation = input(...)
    if operation == "exit":
        break
    try:
        num1 = float(input(...))
        num2 = float(input(...))
    except ValueError:
        print("Invalid number")
        continue
'''

def main():
    calculator()
def addition(a, b):
    return a + b
def subtraction(a, b):
    return a - b
def multiplication(a, b):
    return a * b
def division(a, b):
    if b == 0:
        return "Error : Division by zero"
    return a / b

def calculator():
    while True:
        operation = input("Please enter +, -, /, * or 'exit' to quit: ")
        if operation.lower() == "exit" or operation.lower() == "quit":
            break
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            if operation == "+":
                result = addition(num1, num2)
            elif operation == "-":
                result = subtraction(num1, num2)
            elif operation == "*":
                result = multiplication(num1, num2)
            elif operation == "/":
                result = division(num1, num2)
            else:
                print("Invalid operation")
                continue

            print("Result:", result)

        except ValueError:
            print("Invalid number")
            continue
if __name__ == '__main__':
    main()
