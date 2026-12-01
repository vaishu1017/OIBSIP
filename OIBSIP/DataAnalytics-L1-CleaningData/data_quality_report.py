
import pandas as pd

# Load original and cleaned datasets
original_df = pd.read_csv("dataset/Sample - Superstore.csv", encoding="latin1")
cleaned_df = pd.read_csv("output/cleaned_superstore.csv")

# Create data quality report
report = {
    "Metric": [
        "Total Records",
        "Total Columns",
        "Missing Values",
        "Duplicate Records",
        "Invalid Order Dates",
        "Invalid Ship Dates"
    ],
    "Original Dataset": [
        len(original_df),
        len(original_df.columns),
        original_df.isnull().sum().sum(),
        original_df.duplicated().sum(),
        pd.to_datetime(original_df["Order Date"], errors="coerce").isnull().sum(),
        pd.to_datetime(original_df["Ship Date"], errors="coerce").isnull().sum()
    ],
    "Cleaned Dataset": [
        len(cleaned_df),
        len(cleaned_df.columns),
        cleaned_df.isnull().sum().sum(),
        cleaned_df.duplicated().sum(),
        pd.to_datetime(cleaned_df["order_date"], errors="coerce").isnull().sum(),
        pd.to_datetime(cleaned_df["ship_date"], errors="coerce").isnull().sum()
    ]
}

report_df = pd.DataFrame(report)

# Save report
report_df.to_csv("output/data_quality_report.csv", index=False)

print("\nDATA QUALITY REPORT")
print(report_df.to_string(index=False))

print("\nData quality report saved successfully!")
