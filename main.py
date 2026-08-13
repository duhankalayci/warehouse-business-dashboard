# ====================================
# IMPORTS
# ====================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ====================================
# LOAD DATA
# ====================================

df = pd.read_csv("warehouse_data.csv")

# ====================================
# CREATE CALCULATED COLUMS
# ====================================

df["revenue"] = df["units_sold"] * df["unit_price"]

df["profit"] = (
    (df["unit_price"] - df["unit_cost"])
    * df["units_sold"]
)

df["inventory_value"] = df["quantity_in_stock"] * df["unit_cost"]

df["profit_margin"] = df["profit"] / df["revenue"] * 100

df["stock_status"] = np.where(
    df["quantity_in_stock"] < 50,
    "REORDER",
    "OK"
)

# ====================================
# BUSINESS ANALYSIS
# ====================================

total_revenue = df["revenue"].sum()
total_profit = df["profit"].sum()
total_inventory_value = df["inventory_value"].sum()
total_units_sold = df["units_sold"].sum()
reorder_count = (df["stock_status"] == "REORDER").sum()

revenue_by_category = df.groupby("category")["revenue"].sum()
profit_by_category = df.groupby("category")["profit"].sum()
unit_sold_by_category = df.groupby("category")["units_sold"].sum()
inventory_value_by_category = df.groupby("category")["inventory_value"].sum()
margin_by_category = (profit_by_category / revenue_by_category * 100).round(2)

# Low Stock Products
low_stock = df[df["quantity_in_stock"] < 50]

# Best Margin Product
best_margin_product = df.sort_values(
    by="profit_margin",
    ascending=False
)

# Best Revenue Product
best_revenue_product = df.sort_values(
    by="revenue",
    ascending=False
)

# Best Profit Product
best_profit_product = df.sort_values(
    by="profit",
    ascending=False
)

# Lowest Stock Product
lowest_stock_product = df.sort_values(
    by="quantity_in_stock",
    ascending=True
)

# ====================================
# DASHBOARD CHARTS
# ====================================

# REVENUE CHART

plt.figure()

bars = plt.bar(
    df["product"],
    df["revenue"],
    color=[
        "blue",
        "green",
        "blue",
        "blue",
        "blue",
        "blue",
        "blue",
        "blue"
    ]
)

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        int(bar.get_height()),
        ha="center"
    )

# PROFIT CHART

plt.figure()

bars = plt.bar(
    df["product"],
    df["profit"],
    color=[
        "blue",
        "green",
        "blue",
        "blue",
        "blue",
        "blue",
        "blue",
        "blue"
    ]
)

plt.title("Profit by Product")
plt.xlabel("Product")
plt.ylabel("Profit")
plt.xticks(rotation=45)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        int(bar.get_height()),
        ha="center"
    )

#DASHBOARD V2 CHARTS

plt.figure()

bars = plt.bar(
    revenue_by_category.index,
    revenue_by_category.values
)

plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        int(bar.get_height()),
        ha="center"
    )

#PROFIT BY CATEGORY

plt.figure()

bars = plt.bar(
    profit_by_category.index,
    profit_by_category.values
    
)

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        int(bar.get_height()),
        ha="center"
    )

# INVENTORY VALUE BY CATEGORY

plt.figure()

bars = plt.bar(
    inventory_value_by_category.index,
    inventory_value_by_category.values

)

plt.title("Inventory Value by Category")
plt.xlabel("Category")
plt.ylabel("Inventory Value")

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        int(bar.get_height()),
        ha="center"
    )

# STOCK LEVEL BY PRODUCT

plt.figure()

# Create colors based on stock status
stock_colors = []

for status in df["stock_status"]:
    if status == "REORDER":
        stock_colors.append("red")
    else:
        stock_colors.append("blue")

# Create the chart
bars = plt.bar(
    df["product"],
    df["quantity_in_stock"],
    color=stock_colors
)


plt.title("Stock Level by Product")
plt.xlabel("Product")
plt.ylabel("Stock Level")

# Add numbers above bars
for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        int(bar.get_height()),
        ha="center"
    )

# Reorder threshold
plt.axhline(
    y=50,
    color="red",
    linestyle="--"
)

# PROFIT MARGIN BY CATEGORY

plt.figure()

bars = plt.bar(
    margin_by_category.index,
    margin_by_category.values

)

plt.title("Profit Margin by Category")
plt.xlabel("Category")
plt.ylabel("Profit Margin (%)")

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{bar.get_height()}%",
        ha="center"

    )

plt.show()

# ====================================
# BUSINESS SUMMARY
# ====================================

print()
print("===== BUSINESS SUMMARY =====")
print("Total Revenue:", total_revenue)
print("Total Porfit:", total_profit)
print("Total Inventory Value:", total_inventory_value)
print("Total Units Sold:", total_units_sold)
print("Products Needing Reorder:", reorder_count)
print("Best Revenue Product:", best_revenue_product.iloc[0]["product"])
print("Best Profit Product:", best_profit_product.iloc[0]["product"])
print("Lowest Stock Product:", lowest_stock_product.iloc[0]["product"])
print("Lowest Stock Quantity:", lowest_stock_product.iloc[0]["quantity_in_stock"])