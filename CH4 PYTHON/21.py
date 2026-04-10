# Open file
file = open("names.txt", "r")

# Read line by line
for line in file:
    print(line.strip())

file.close()
