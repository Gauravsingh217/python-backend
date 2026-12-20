import pandas as pd

# Concatenating
group1 = pd.DataFrame({"Name": ["Swara", "Bharat"], "Marks": [85, 78]})
group2 = pd.DataFrame({"Name": ["Charu", "Dev"], "Marks": [65, 59]})
combined = pd.concat([group1, group2], ignore_index=True)
print("Concatenated:\n", combined)

# Merging
student = pd.DataFrame({"Rno": [101, 102, 103], "Name": ["Ashish", "Charu", "Dev"]})
marks = pd.DataFrame({
    "Rno": [101, 102, 103],
    "Python": [78, 65, 85],
    "DSA": [87, 84, 85],
    "ADBMS": [85, 86, 87],
    "NT": [74, 65, 89]
})

print("\nInner Join:\n", pd.merge(student, marks, on="Rno", how="inner"))
print("\nLeft Join:\n", pd.merge(student, marks, on="Rno", how="left"))
print("\nOuter Join:\n", pd.merge(student, marks, on="Rno", how="outer"))