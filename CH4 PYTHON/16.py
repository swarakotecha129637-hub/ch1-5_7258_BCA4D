# Input number
n = int(input("Enter value of n: "))

# Create list
square_list = []

for i in range(1, n + 1):
    square_list.append(i * i)

# Display list
print("List of squares:", square_list)
