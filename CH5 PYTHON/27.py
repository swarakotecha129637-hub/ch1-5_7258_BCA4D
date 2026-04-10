import matplotlib.pyplot as plt

# Sample data
labels = ["Math", "Science", "English", "History"]
marks = [85, 90, 78, 88]
colors = ["red", "blue", "green", "orange"]

# Pie chart
plt.pie(marks, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)

# Parameters
plt.title("Marks Distribution")
plt.axis('equal')  # Equal circle

plt.show()
