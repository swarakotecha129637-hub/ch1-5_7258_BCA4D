# Input marks of 4 subjects
m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))
m4 = float(input("Enter marks of subject 4: "))

# Calculate total and percentage
total = m1 + m2 + m3 + m4
percentage = total / 4

# Check result
if m1 < 40 or m2 < 40 or m3 < 40 or m4 < 40:
    result = "FAIL"
    grade = "With Held**"
else:
    result = "PASS"
    
    # Assign grade
    if percentage >= 75:
        grade = "Distinction"
    elif percentage >= 60:
        grade = "First Class"
    elif percentage >= 50:
        grade = "Second Class"
    else:
        grade = "Pass Class"

# Display output
print("Total:", total)
print("Percentage:", percentage)
print("Result:", result)
print("Grade:", grade)
