import pandas as pd

# Load the dataset
df = pd.read_csv("sales_data.csv")

print("Sales Dataset:")
print(df)

print("\n----- Business Insights -----")

# Total Quantity Sold
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)

# Total Sales Value
df["Total_Sales"] = df["Quantity"] * df["Price"]
total_sales = df["Total_Sales"].sum()
print("Total Sales: ₹", total_sales)

# Average Price
average_price = df["Price"].mean()
print("Average Price: ₹", round(average_price, 2))

# Maximum Price
max_price = df["Price"].max()
print("Highest Product Price: ₹", max_price)

# Minimum Price
min_price = df["Price"].min()
print("Lowest Product Price: ₹", min_price)

# Number of Products
count_products = df["Product"].count()
print("Number of Products:", count_products)