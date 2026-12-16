import numpy as np

consumption = np.array([
    [2.1, 1.8, 1.5, 2.8],
    [3.6, 4.5, 4.3, 4.9],
    [6.9, 9.6, 6.6, 6.7]
])

print("Peak Consumption:", np.max(consumption))
print("Peak Hour index:", np.argmax(consumption))
print("Average consumption:", np.mean(consumption))
print("Variation (std):", np.std(consumption))