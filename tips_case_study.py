import seaborn as sns

# Load the tips dataset
tips = sns.load_dataset("tips")

# Extract total_bill and tip as NumPy arrays
total_bill_np = tips["total_bill"].to_numpy()
tip_np = tips["tip"].to_numpy()

print("NumPy Array total_bill:")
print(total_bill_np[:10])

print("\nNumPy Array tip:")
print(tip_np[:10])