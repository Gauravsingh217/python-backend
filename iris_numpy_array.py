import seaborn as sns
import numpy as np

sepal = sns.load_dataset('iris')

total_np = sepal['sepal_length'].to_numpy()
print("First five elements:", total_np[:5])
print("Shape:", total_np.shape)