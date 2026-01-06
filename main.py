# Week 4 - Final Project
# E-commerce Sales Data Analysis & Visualization
# Author: Srinath S V

import pandas as pd
import matplotlib.pyplot as plt
import os

# Create folders if not present the Project
os.makedirs("visualizations", exist_ok=True)
os.makedirs("report", exist_ok=True)

# ---------- DATA LOADING ----------
df = pd.read_excel("data/sales_dataset.xlsx")
print("Dataset loaded successfully.\n")

# ---------- DATA CLEANING ----------
print("Missing values before cleaning:\n", df.isna().sum(), "\n")

df = df.dropna()
df = df.drop_duplicates()

print("Missing values after cleaning:\n", df.isna().sum(), "\n")

# Convert data date column into  Order Date column
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

# ---------- BASIC ANALYSIS ----------
total_revenue = df["Total Revenue"].sum()
total_profit = df["Total Profit"].sum()
avg_profit = df["Total Profit"].mean()

print("📊 KEY METRICS")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Total Profit: ₹{total_profit:,.2f}")
print(f"Average Profit Per Order: ₹{avg_profit:,.2f}\n")

# ---------- GROUPED ANALYSIS(dive the data into different groups for easy understand ) ----------
profit_by_item = df.groupby("Item Type")["Total Profit"].sum()
revenue_by_region = df.groupby("Region")["Total Revenue"].sum()
monthly_sales = df.groupby(df["Order Date"].dt.to_period("M"))["Total Revenue"].sum()

# Additional charts
profit_trend = df.groupby(df["Order Date"].dt.to_period("M"))["Total Profit"].sum()
units_by_item = df.groupby("Item Type")["Units Sold"].sum()
profit_revenue_compare = df.groupby("Item Type")[["Total Revenue", "Total Profit"]].sum()
channel_revenue = df.groupby("Sales Channel")["Total Revenue"].sum()

# ---------- CHART 1: Profit by Item Type (Bar) ----------
profit_by_item.plot(kind="bar")
plt.title("Profit by Item Type")
plt.xlabel("Item Type")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("visualizations/profit_by_itemtype_bar.png")
plt.close()

# ---------- CHART 2: Revenue Share by Region (Pie) ----------
revenue_by_region.plot(kind="pie", autopct="%1.1f%%")
plt.title("Revenue Share by Region")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/revenue_by_region_pie.png")
plt.close()

# ---------- CHART 3: Monthly Sales Trend (Line) ----------
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("visualizations/sales_trend_line.png")
plt.close()

#---------------ADDITIONAL CHATS ---------------
# ---------- EXTRA CHART 4: Revenue vs Profit by Item Type ----------
profit_revenue_compare.plot(kind="bar")
plt.title("Revenue vs Profit by Item Type")
plt.xlabel("Item Type")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("visualizations/revenue_vs_profit_itemtype.png")
plt.close()

# ---------- EXTRA CHART 5: Sales Channel Revenue Share ----------
channel_revenue.plot(kind="pie", autopct="%1.1f%%")
plt.title("Revenue Share by Sales Channel")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/revenue_by_channel_pie.png")
plt.close()

# ---------- EXTRA CHART 6: Units Sold by Item Type ----------
units_by_item.plot(kind="bar")
plt.title("Units Sold by Item Type")
plt.xlabel("Item Type")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("visualizations/units_sold_itemtype_bar.png")
plt.close()

# ---------- EXTRA CHART 7: Monthly Profit Trend ----------
profit_trend.plot(kind="line", marker="o")
plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig("visualizations/profit_trend_line.png")
plt.close()

print("All charts generated successfully in visualizations/ folder.")
print("Project completed.")
