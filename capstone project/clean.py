import os

os.makedirs("charts", exist_ok=True)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA_FILE = "data/capstone_retail.csv"

df = pd.read_csv(DATA_FILE)

print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())




df.columns = df.columns.str.lower().str.replace(" ", "_")


df["order_date"] = pd.to_datetime(
    df["order_date"], format="mixed", errors="coerce"
)


df = df.dropna(subset=["order_date"])


df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)


df = df[df["quantity_sold"] != 9999]


df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].median()
)


df["region"] = df["region"].fillna("Unknown")


df["product_category"] = (
    df["product_category"].str.strip().str.title()
)


df["product_category"] = df["product_category"].replace({
    "Electronix": "Electronics",
    "Furnitu Re": "Furniture"
})


df = df.drop_duplicates()

print("Clean shape:", df.shape)


df["revenue"] = df["unit_price"] * df["quantity_sold"]


df["month"] = df["order_date"].dt.month
df["quarter"] = df["order_date"].dt.quarter


print("\nDescriptive Statistics:")
print(df.describe())

print("\nRevenue by Region:")
print(df.groupby("region")["revenue"].sum())

df.to_csv("data/clean_data.csv", index=False)


df.to_csv("data/clean_data.csv", index=False)

print("\nCapstone complete!")
print("Clean data saved successfully.")
print("Charts saved in the charts folder.")





# Business question 1: 


category_revenue = df.groupby(
    "product_category"
)["revenue"].sum().sort_values(ascending=False)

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


# Business question 2: 


returns = df[df["unit_price"] < 0].copy()


category_returns = returns.groupby(
    "product_category"
).size().sort_values(ascending=False)

print("\nReturns by Product Category:")
print(category_returns)


plt.figure(figsize=(10, 6))

category_returns.plot(kind="bar")

plt.title("Number of Returns by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Number of Returns")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/chart2.png", dpi=150, bbox_inches="tight")
plt.show()


# Business question 3: 


segment_quantity = df.groupby(
    "customer_segment"
)["quantity_sold"].mean()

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