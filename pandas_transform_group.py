import pandas as pd

df = pd.read_csv("sales.csv")

# Revenue & Price Category
df["Revenue"] = df["Quantity"] * df["Price"]
df["Price_Category"] = df["Price"].apply(
    lambda x: "Premium" if x > 100 else ("Medium" if x >= 30 else "Budget")
)

# Flat 10% discount
df["Discount"] = df["Price"] * 0.10
df["Disc_Price"] = df["Price"] - df["Discount"]

# Category-specific discount
disc_rates = {
    "Electronics": 0.10,
    "Furniture": 0.15,
    "Office Supplies": 0.15,
    "Stationery": 0.08
}
df["Discount_Rate"] = df["Category"].map(disc_rates)
df["Final_Price"] = df["Price"] * (1 - df["Discount_Rate"])
print(df[["Product", "Category", "Price", "Discount_Rate", "Final_Price"]])

# Grouping & Aggregation
category_report = df.groupby("Category").agg(
    Total_ord=("OrderID", "count"),
    Total_qty=("Quantity", "sum"),
    Total_rev=("Revenue", "sum"),
    Avg_order_revenue=("Revenue", "mean"),
    Avg_Unit_price=("Price", "mean")
)
print("\nCategory Report:\n", category_report.round(2))

# Overall summary
print("\nTotal Revenue:", round(df["Revenue"].sum(), 2))
print("Total Quantity Sold:", df["Quantity"].sum())
print("Average Revenue per Order:", round(df["Revenue"].mean(), 2))
print("Highest Order Revenue:", df["Revenue"].max())
print("Lowest Order Revenue:", df["Revenue"].min())
print("Total Orders:", df["OrderID"].count())