# Define function
def calculate(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"
    else:
        return "Invalid operator"

# Input
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

# Call function
result = calculate(x, y, operator)

print("Result:", result)
