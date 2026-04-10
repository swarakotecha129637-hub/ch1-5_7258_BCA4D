import matplotlib.pyplot as plt

# Sample data
data = [10, 20, 30, 40, 50, 60, 70, 80]

# Box plot
plt.boxplot(data, patch_artist=True)

# Parameters
plt.title("Box Plot Example")
plt.ylabel("Values")

plt.show()
