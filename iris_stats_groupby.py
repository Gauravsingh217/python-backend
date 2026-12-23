import seaborn as sns
import numpy as np
import pandas as pd

sepal = sns.load_dataset('iris')
num_cols = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']

# Statistical summary using NumPy
stats_df = pd.DataFrame({
    'Mean': [np.mean(sepal[col]) for col in num_cols],
    'Median': [np.median(sepal[col]) for col in num_cols],
    'Std Dev': [np.std(sepal[col]) for col in num_cols]
}, index=num_cols)

print("Statistical Summary (NumPy):")
print(stats_df)

# Group by species and calculate averages
species_avg = sepal.groupby('species')[num_cols].mean()
print("\nSpecies-wise Averages:")
print(species_avg)

# Species with highest average petal length
highest_species = species_avg['petal_length'].idxmax()
highest_value = species_avg['petal_length'].max()
print(f"\nSpecies with highest average petal length: {highest_species} ({highest_value})")