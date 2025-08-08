import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ============================
# 1. Load CSV data into a DataFrame
# ============================
# The CSV file should have columns: data, product, category, price, quantity
df = pd.read_csv("data/sales.csv")

# ============================
# 2. Calculate total price for each sale
# ============================
# Multiplying 'price' by 'quantity' to get total revenue per row
df["total"] = df["price"] * df["quantity"]

# ============================
# 3. Calculate total store revenue
# ============================
total_revenue = df["total"].sum()
print(f"📊 Total Store Revenue: ${total_revenue}")

# ============================
# 4. Calculate average price per category
# ============================
# Group by category and calculate the mean of 'price'
avg_price_by_category = df.groupby("category")["price"].mean()
print("\n📈 Average Price by Category:")
print(avg_price_by_category)

# ============================
# 5. Filter sales with total revenue over $1000
# ============================
big_sales = df[df["total"] > 1000]
print("\n💰 Sales Over $1000:")
print(big_sales)

# ============================
# 6. Daily revenue analysis
# ============================


# Group sales by date and sum the total revenue
daily_revenue = df.groupby("date")["total"].sum()

# ============================
# 7. Plot daily revenue as a bar chart
# ============================
plt.figure(figsize=(8, 5))
daily_revenue.plot(kind="bar", color="skyblue")
plt.title("Daily Store Revenue")
plt.ylabel("Revenue ($)")
plt.xlabel("Date")
plt.tight_layout()
plt.savefig("daily_revenue.png")  # Save the chart as an image file
plt.show()

# ============================
# 8. Statistical analysis using NumPy
# ============================
prices = np.array(df["price"])  # Convert price column to NumPy array
print("\n📌 Price Statistics:")
print(f"Minimum Price: ${np.min(prices)}")
print(f"Maximum Price: ${np.max(prices)}")
print(f"Standard Deviation: {np.std(prices):.2f}")