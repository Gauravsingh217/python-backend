import seaborn as sns

# Load the tips dataset
tips = sns.load_dataset("tips")

# Detect missing values in total_bill and tip
missing_total_bill = tips["total_bill"].isna().sum()
missing_tip = tips["tip"].isna().sum()

print("Missing total_bill values:", missing_total_bill)
print("Missing tip values:", missing_tip)