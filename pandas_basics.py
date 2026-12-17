import pandas as pd

# Series
marks = pd.Series([78, 89, 63, 56], index=["Rohit", "Aarya", "Swara", "Ketan"])
print(marks)
print("Rohit & Swara:", marks["Rohit"], marks["Swara"])

# DataFrame
data = {
    "stud_name": ["Rohit", "Aarya", "Swara", "Ketan"],
    "Python": [78, 85, 94, 82],
    "DSA": [89, 45, 96, 79],
    "ADBMS": [63, 95, 68, 69],
    "NT": [82, 79, 69, 63]
}
df = pd.DataFrame(data)
print("\nDataFrame:\n", df)
print("Shape:", df.shape)
print("Columns:", df.columns)
print("Dtypes:\n", df.dtypes)

# Selection
print("\nStudent names:\n", df["stud_name"])
print("\nRows 1 to 3:\n", df.loc[1:3])

# Add and drop column
df["Average"] = df[["Python", "DSA", "ADBMS", "NT"]].mean(axis=1)
print("\nWith Average:\n", df)

df.drop(columns=["Average"], inplace=True)
print("\nAfter dropping Average:\n", df)