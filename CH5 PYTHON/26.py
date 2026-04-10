import matplotlib.pyplot as plt

# Sample data
subjects = ["Math", "Science", "English", "History"]
marks = [85, 90, 78, 88]

# Bar plot
plt.bar(subjects, marks, color='skyblue', edgecolor='black')

# Parameters
plt.title("Student Marks Bar Chart")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.grid(axis='y', linestyle='--')

plt.show()
