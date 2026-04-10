# Open file
file = open("numbers.txt", "r")

total = 0
count = 0

for line in file:
    num = float(line.strip())
    print(num)
    total += num
    count += 1

file.close()

# Calculate average
if count != 0:
    avg = total / count
else:
    avg = 0

print("Total:", total)
print("Average:", avg)
