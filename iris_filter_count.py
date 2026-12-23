import seaborn as sns

sepal = sns.load_dataset('iris')

# Filter records where petal_length > 4.5
filtered_df = sepal[sepal['petal_length'] > 4.5]
print("Filtered records:")
print(filtered_df)

# Count flowers per species in filtered dataset
species_counts = filtered_df['species'].value_counts()
print("\nFlower count per species:")
print(species_counts)