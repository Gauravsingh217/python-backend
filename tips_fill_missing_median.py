import seaborn as sns

# Load the tips dataset
tips = sns.load_dataset("tips")

# Fill missing tip values with the median
median_tip = tips["tip"].median()
tips["tip"] = tips["tip"].fillna(median_tip)

print("Median tip:", median_tip)
print("Missing tip values after filling:", tips["tip"].isna().sum())