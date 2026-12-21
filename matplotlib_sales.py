import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")
df["Revenue"] = df["Quantity"] * df["Price"]

cat_summary = df.groupby("Category").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_revenue=("Revenue", "sum")
)

# 1. Bar chart - Product-wise revenue
df.groupby("Product")["Revenue"].sum().plot(kind="bar", title="Product-wise Revenue")
plt.tight_layout()
plt.show()

# 2. Subplots - Category quantity & revenue
cat_summary.plot(kind="bar", subplots=True, layout=(1, 2), figsize=(12, 5), legend=False)
plt.tight_layout()
plt.show()

# 3. Horizontal bar - Top 5 products
top5 = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(5)
top5.plot(kind="barh", color="teal", edgecolor="black")
plt.title("Top 5 Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.show()

# 4. Pie chart - Category quantity sold
cat_qty = df.groupby("Category")["Quantity"].sum()
plt.pie(cat_qty, labels=cat_qty.index, autopct="%1.1f%%", startangle=90)
plt.title("Category-wise Quantity Sold")
plt.show()

# 5. Histogram - Product price distribution
plt.hist(df["Price"], bins=6, color="orange", edgecolor="green")
plt.title("Distribution of Product Price")
plt.xlabel("Product Price")
plt.ylabel("No. of Products")
plt.show()

# 6. Scatter plot - Quantity vs Revenue
plt.scatter(df["Quantity"], df["Revenue"], color="green", s=80)
plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

# 7. Line plot - Revenue across orders
plt.plot(df["OrderID"], df["Revenue"], color="orange", marker="*")
plt.title("Revenue Across Orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()
