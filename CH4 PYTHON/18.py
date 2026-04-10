# Input comma-separated numbers
values = input("Enter numbers separated by commas: ")

# Convert to list
num_list = values.split(",")

# Convert to tuple
num_tuple = tuple(num_list)

# Display results
print("List:", num_list)
print("Tuple:", num_tuple)
