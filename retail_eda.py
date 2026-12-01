
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the dataset
df = pd.read_csv("dataset/Sample - Superstore.csv", encoding="latin1")

print("DATASET LOADED SUCCESSFULLY!")

# Display first 5 rows
print("\nFIRST 5 ROWS:")
print(df.head())

# Dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Column information
print("\nDATASET INFORMATION:")
df.info()

# Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Descriptive statistics
print("\nDESCRIPTIVE STATISTICS:")
print(df.describe())

# Convert Order Date into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%m/%d/%Y"
)

print("\nDATE CONVERSION:")
print(df["Order Date"].head())

# Monthly Sales Analysis
monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

print("\nMONTHLY SALES:")
print(monthly_sales)

# Quarterly Sales Analysis
quarterly_sales = df.groupby(
    df["Order Date"].dt.to_period("Q")
)["Sales"].sum()

print("\nQUARTERLY SALES:")
print(quarterly_sales)
# Monthly Sales Trend Chart
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend (2014–2017)")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()

plt.savefig("output/monthly_sales_trend.png")
plt.show()


# Quarterly Sales Trend Chart
plt.figure(figsize=(12, 6))

plt.plot(
    quarterly_sales.index.astype(str),
    quarterly_sales.values,
    marker="o"
)

plt.title("Quarterly Sales Trend (2014–2017)")
plt.xlabel("Quarter")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("output/quarterly_sales_trend.png")
plt.show()

print("\nSALES TREND CHARTS SAVED SUCCESSFULLY!")
# Top 10 Best-Selling Products
top_products = df.groupby("Product Name")["Quantity"].sum().sort_values(
    ascending=False
).head(10)

print("\nTOP 10 BEST-SELLING PRODUCTS:")
print(top_products)


# Sales by Category
category_sales = df.groupby("Category")["Sales"].sum().sort_values(
    ascending=False
)

print("\nSALES BY CATEGORY:")
print(category_sales)


# Top 10 Products Chart
plt.figure(figsize=(12, 6))

top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Quantity Sold")
plt.ylabel("Product Name")
plt.tight_layout()

plt.savefig("output/top_10_products.png")
plt.show()


# Category Sales Chart
plt.figure(figsize=(8, 5))

category_sales.plot(kind="bar")

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("output/category_sales.png")
plt.show()

print("\nPRODUCT AND CATEGORY CHARTS SAVED SUCCESSFULLY!")
# Customer Segment Analysis
segment_sales = df.groupby("Segment")["Sales"].sum().sort_values(
    ascending=False
)

print("\nSALES BY CUSTOMER SEGMENT:")
print(segment_sales)


# Regional Sales Analysis
region_sales = df.groupby("Region")["Sales"].sum().sort_values(
    ascending=False
)

print("\nSALES BY REGION:")
print(region_sales)


# Customer Segment Chart
plt.figure(figsize=(8, 5))

segment_sales.plot(kind="bar")

plt.title("Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("output/customer_segment_sales.png")
plt.show()


# Regional Sales Chart
plt.figure(figsize=(8, 5))

region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("output/regional_sales.png")
plt.show()

print("\nCUSTOMER AND REGIONAL ANALYSIS COMPLETED!")
# Correlation Analysis
numeric_df = df[["Sales", "Quantity", "Discount", "Profit"]]

correlation = numeric_df.corr()

print("\nCORRELATION MATRIX:")
print(correlation)


# Correlation Heatmap
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Heatmap of Retail Sales")
plt.tight_layout()

plt.savefig("output/correlation_heatmap.png")
plt.show()

print("\nCORRELATION HEATMAP SAVED SUCCESSFULLY!")

# Detailed Descriptive Statistics
numeric_columns = ["Sales", "Quantity", "Discount", "Profit"]

print("\nDETAILED DESCRIPTIVE STATISTICS:")

for column in numeric_columns:
    print(f"\n{column}")
    print("Mean:", df[column].mean())
    print("Median:", df[column].median())
    print("Mode:", df[column].mode()[0])
    print("Standard Deviation:", df[column].std())

print("\nDESCRIPTIVE STATISTICS COMPLETED!")