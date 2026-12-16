import numpy as np

# Rows = products, Columns = days
sales = np.array([
    [100, 120, 150, 130, 160],
    [80, 95, 84, 57, 69],
    [200, 250, 156, 270, 203]
])
products = np.array(["Laptop", "Headphone", "Mobile"])

tot_sales = sales.sum(axis=1)
print("Total sales per product:", tot_sales)
print("Total sales per day:", sales.sum(axis=0))
print("Average sales per day:", sales.mean(axis=0))
print("Best selling product:", products[np.argmax(tot_sales)])