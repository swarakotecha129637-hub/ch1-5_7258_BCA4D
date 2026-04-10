# Input number
n = int(input("Enter value of n: "))

# Create dictionary
square_dict = {}

for i in range(1, n + 1):
    square_dict[i] = i * i

# Display dictionary
print("Dictionary:", square_dict)
