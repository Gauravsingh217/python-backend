import numpy as np

mark = np.array([78, 85, 53, 95])
print("Average:", mark.mean())

students = np.array(["Sneha", "Harshit", "Reva", "Ketan", "Swara"])
marks = np.array([
    [78, 85, 53, 95],
    [89, 45, 96, 79],
    [63, 65, 68, 69],
    [56, 58, 71, 63],
    [86, 69, 76, 89]
])

stud_avg = marks.mean(axis=1)
print("Student-wise average:", stud_avg)
print("At-risk students (<65):", students[stud_avg < 65])
print("Top students (>75):", students[stud_avg > 75])

print("Failed subjects per student:", (marks < 40).sum(axis=1))
print("Failed students per subject:", (marks < 40).sum(axis=0))
print("Highest per subject:", marks.max(axis=0))
print("Highest per student:", marks.max(axis=1))
print("Lowest per subject:", marks.min(axis=0))

updated_marks = np.clip(marks + 5, 0, 100)
print("Updated marks (+5 grace):\n", updated_marks)