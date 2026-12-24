import seaborn as sns

# Load the tips dataset
tips = sns.load_dataset("tips")

# Calculate tip percentage and rank customers (highest first)
tips["tip_percent"] = (tips["tip"] / tips["total_bill"]) * 100
tips["tip_rank"] = tips["tip_percent"].rank(ascending=False)

print("Customers with tip percentage and rank (first 5 rows):")
print(tips[["total_bill", "tip", "tip_percent", "tip_rank"]].head())