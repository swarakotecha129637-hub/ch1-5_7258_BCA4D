import matplotlib.pyplot as plt

# Sample data
days = [1, 2, 3, 4, 5]
sales = [100, 150, 130, 170, 160]

# Line plot
plt.plot(days, sales, marker='o', linestyle='-', color='blue')

# Parameters
plt.title("Sales Over Days")
plt.xlabel("Days")
plt.ylabel("Sales")
plt.grid(True)

plt.show()
