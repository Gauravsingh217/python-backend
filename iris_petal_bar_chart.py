import seaborn as sns
import matplotlib.pyplot as plt

sepal = sns.load_dataset('iris')

avg_petal_length = sepal.groupby('species')['petal_length'].mean()
print(avg_petal_length)

colors = ['yellow', 'red', 'purple']
plt.figure(figsize=(7, 5))
plt.bar(avg_petal_length.index, avg_petal_length.values, color=colors)

plt.title('Average Petal Length by Iris Species')
plt.xlabel('Iris Species')
plt.ylabel('Average Petal Length')
plt.show()