# Function to calculate factorial
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

# Input number
num = int(input("Enter a number: "))

# Call function
result = factorial(num)

print("Factorial =", result)
