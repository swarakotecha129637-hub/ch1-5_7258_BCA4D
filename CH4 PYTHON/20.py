# Open file in write mode
file = open("names.txt", "w")

n = int(input("How many names? "))

for i in range(n):
    name = input("Enter name: ")
    file.write(name + "\n")

file.close()
print("Names saved successfully.")
