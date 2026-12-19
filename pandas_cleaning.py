import pandas as pd

data = {
    "Name": ["Rohan", "Harshita", "Tanay", "Chitra", "Chitra"],
    "Marks": [78, 65, None, 85, 85],
    "Attendance": [72, 56, 42, None, None]
}
df = pd.DataFrame(data)
print("Original:\n", df)
print("\nMissing values:\n", df.isnull().sum())
print("\nDropped missing:\n", df.dropna())

# Fill missing values with mean
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
print("\nFilled missing:\n", df)

# Remove duplicates
print("\nDuplicates:\n", df.duplicated())
df = df.drop_duplicates()
print("\nAfter removing duplicates:\n", df)