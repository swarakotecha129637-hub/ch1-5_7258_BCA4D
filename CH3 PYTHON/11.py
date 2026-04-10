# Input number
num = int(input("Enter a number: "))

fact = 1

# Calculate factorial
for i in range(1, num + 1):
    fact *= i

print("Factorial =", fact)
