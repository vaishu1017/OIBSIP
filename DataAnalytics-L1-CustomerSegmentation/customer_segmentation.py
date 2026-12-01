
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Create output folder
output_folder = Path("DataAnalytics-L1-CustomerSegmentation/output")
output_folder.mkdir(parents=True, exist_ok=True)

# Load dataset
file_path = "DataAnalytics-L1-CustomerSegmentation/dataset/Online Retail.xlsx"
df = pd.read_excel(file_path)

print("DATASET LOADED SUCCESSFULLY!")
print("Original Dataset Shape:", df.shape)

# Data cleaning
df = df.dropna(subset=["CustomerID"])
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# Calculate total purchase amount
df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

print("\nDATA CLEANING COMPLETED!")
print("Cleaned Dataset Shape:", df.shape)

# Convert invoice date
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create reference date
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# RFM Analysis
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (reference_date - x.max()).days,
    "InvoiceNo": "nunique",
    "TotalAmount": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

print("\nRFM ANALYSIS COMPLETED!")
print(rfm.head())

# Calculate RFM scores
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

# Combine scores
rfm["RFM_Score"] = (
    rfm["R_Score"] +
    rfm["F_Score"] +
    rfm["M_Score"]
)

# Customer segmentation
def segment_customer(score):
    if score >= 10:
        return "Champions"
    elif score >= 8:
        return "Loyal Customers"
    elif score >= 6:
        return "Potential Customers"
    elif score >= 4:
        return "At Risk"
    else:
        return "Others"

rfm["Customer_Segment"] = rfm["RFM_Score"].apply(segment_customer)

# Save results
rfm.to_csv(output_folder / "customer_segments.csv")

print("\nCUSTOMER SEGMENTATION COMPLETED!")
print("\nSEGMENT SUMMARY:")
print(rfm["Customer_Segment"].value_counts())

# Chart 1: Customer segment distribution
plt.figure(figsize=(10, 6))
sns.countplot(
    data=rfm,
    x="Customer_Segment",
    order=rfm["Customer_Segment"].value_counts().index
)
plt.title("Customer Segment Distribution")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(output_folder / "customer_segment_distribution.png")
plt.show()

# Chart 2: Recency vs Monetary
plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=rfm,
    x="Recency",
    y="Monetary",
    hue="Customer_Segment",
    alpha=0.7
)
plt.title("Customer Recency vs Monetary Value")
plt.tight_layout()
plt.savefig(output_folder / "recency_vs_monetary.png")
plt.show()

print("\nOUTPUT FILES SAVED SUCCESSFULLY!")
