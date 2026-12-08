
# ISM2411 CAPSTONE PROJECT
# Retail Store Sales Analysis

import os
import pandas as pd
import matplotlib.pyplot as plt

# Create charts folder if it does not exist
os.makedirs("charts", exist_ok=True)


# 1. LOAD DATA

DATA_FILE = "data/capstone_retail.csv"

df = pd.read_csv(DATA_FILE)

print("=" * 50)
print("1. LOADING DATA")
print("=" * 50)

print("Raw shape:", df.shape)
print("\nFirst five rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nMissing values before cleaning:")
print(df.isnull().sum())


# 2. CLEAN DATA

print("\n" + "=" * 50)
print("2. CLEANING DATA")
print("=" * 50)

# Standardize column names
df.columns = (
    df.columns.str.lower()
    .str.strip()
    .str.replace(" ", "_")
)

# Convert order_date into a date format
df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="mixed",
    errors="coerce"
)

# Remove rows with invalid or missing dates
df = df.dropna(subset=["order_date"]).copy()

# Clean unit_price by removing dollar signs and commas
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

# Convert prices to numeric values
df["unit_price"] = pd.to_numeric(
    df["unit_price"],
    errors="coerce"
)

# Remove rows with invalid or missing prices
df = df.dropna(subset=["unit_price"]).copy()

# Convert quantity_sold to numeric values
df["quantity_sold"] = pd.to_numeric(
    df["quantity_sold"],
    errors="coerce"
)

# Remove invalid placeholder quantity
df = df[df["quantity_sold"] != 9999].copy()

# Fill missing quantities with the median
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].median()
)

# Fill missing regions
df["region"] = df["region"].fillna("Unknown")

# Clean product category names
df["product_category"] = (
    df["product_category"]
    .astype("string")
    .str.strip()
    .str.title()
)

# Correct category spelling errors
df["product_category"] = df["product_category"].replace({
    "Electronix": "Electronics",
    "Furnitu Re": "Furniture"
})

# Remove duplicate rows
df = df.drop_duplicates().copy()

print("Clean shape:", df.shape)


# 3. CREATE DERIVED COLUMNS

print("\n" + "=" * 50)
print("3. CREATING DERIVED COLUMNS")
print("=" * 50)

# Calculate revenue
# Negative prices are kept to represent returns
df["revenue"] = df["unit_price"] * df["quantity_sold"]

# Extract month and quarter from order date
df["month"] = df["order_date"].dt.month
df["quarter"] = df["order_date"].dt.quarter

print("Created revenue, month, and quarter columns.")


# 4. DESCRIPTIVE SUMMARY

print("\n" + "=" * 50)
print("4. DESCRIPTIVE SUMMARY")
print("=" * 50)

print("\nDescriptive Statistics:")
print(df.describe())

print("\nRevenue by Region:")
print(df.groupby("region")["revenue"].sum().sort_values(
    ascending=False
))

print("\nMissing values after cleaning:")
print(df.isnull().sum())


# 5. BUSINESS QUESTION 1

print("\n" + "=" * 50)
print("5. BUSINESS QUESTION 1")
print("=" * 50)

# Total revenue by product category
category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Product Category:")
print(category_revenue)

plt.figure(figsize=(10, 6))

category_revenue.plot(kind="bar")

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/chart1.png", dpi=150, bbox_inches="tight")
plt.show()


# 6. BUSINESS QUESTION 2

print("\n" + "=" * 50)
print("6. BUSINESS QUESTION 2")
print("=" * 50)

# Select rows with negative prices to identify returns
returns = df[df["unit_price"] < 0].copy()

# Count return records by product category
category_returns = (
    returns.groupby("product_category")
    .size()
    .sort_values(ascending=False)
)

print("\nNumber of Return Records by Product Category:")
print(category_returns)

plt.figure(figsize=(10, 6))

category_returns.plot(kind="bar")

plt.title("Number of Returns by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Number of Return Records")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/chart2.png", dpi=150, bbox_inches="tight")
plt.show()


# 7. BUSINESS QUESTION 3

print("\n" + "=" * 50)
print("7. BUSINESS QUESTION 3")
print("=" * 50)

# Calculate average quantity sold by customer segment
segment_quantity = (
    df.groupby("customer_segment")["quantity_sold"]
    .mean()
)

print("\nAverage Quantity by Customer Segment:")
print(segment_quantity)

plt.figure(figsize=(8, 6))

segment_quantity.plot(kind="bar")

plt.title("Average Quantity Sold by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Average Quantity Sold")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("charts/chart3.png", dpi=150, bbox_inches="tight")
plt.show()


# 8. SAVE CLEANED DATA

print("\n" + "=" * 50)
print("8. SAVING CLEANED DATA")
print("=" * 50)

df.to_csv("data/clean_data.csv", index=False)

print("Clean data saved successfully.")
print("Chart 1 saved: charts/chart1.png")
print("Chart 2 saved: charts/chart2.png")
print("Chart 3 saved: charts/chart3.png")

print("\n" + "=" * 50)
print("CAPSTONE COMPLETE!")
print("=" * 50)
