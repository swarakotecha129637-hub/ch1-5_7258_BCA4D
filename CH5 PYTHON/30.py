import matplotlib.pyplot as plt

# Sample data
x = [1, 2, 3, 4, 5]
y = [5, 7, 6, 8, 7]

# Scatter plot
plt.scatter(x, y, color='red', marker='o')

# Parameters
plt.title("Scatter Plot Example")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.grid(True)

plt.show()
