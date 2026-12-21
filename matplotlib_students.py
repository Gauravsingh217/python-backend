import numpy as np
import matplotlib.pyplot as plt

students = ["Charu", "Bharat", "Swara", "Ashish", "Rohan"]
subjects = ["Python", "DSA", "ADBMS", "NT"]
marks = np.array([
    [78, 85, 53, 95],
    [89, 45, 96, 79],
    [63, 65, 68, 69],
    [56, 58, 71, 63],
    [86, 69, 76, 89]
])

# 1. Multiple line plot
markers = ["o", "s", "^", "d", "*"]
for i, name in enumerate(students):
    plt.plot(subjects, marks[i], marker=markers[i], label=name)
plt.title("Subject-wise Student Performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.legend()
plt.grid(True)
plt.show()

# 2. Scatter plot (Study hours vs Marks)
study_hrs = np.array([1, 2, 3, 4, 5, 6, 7])
stud_marks = np.array([40, 78, 56, 85, 60, 96, 74])
plt.scatter(study_hrs, stud_marks, color="green")
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

# 3. Histogram of all marks
plt.hist(marks.flatten(), bins=5, color="skyblue", edgecolor="black")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()