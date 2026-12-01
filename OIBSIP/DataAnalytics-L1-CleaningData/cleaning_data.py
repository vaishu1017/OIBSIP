import pandas as pd
df = pd.read_csv("dataset/Sample - Superstore.csv", encoding="latin1")
print("DATASET LOADED SUCCESSFULLY!")
print("\nFIRST 5 ROWS:")
print(df.head())
print("\nDATASET SHAPE:")
print(df.shape)
print("\nDATASET INFORMATION:")
df.info()
print("\nMISSING VALUES:")
print(df.isnull().sum())
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())
cleaned_df = df.copy()
cleaned_df.columns = (
    cleaned_df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)
text_columns = cleaned_df.select_dtypes(
    include="object"
).columns
for col in text_columns:
    cleaned_df[col] = cleaned_df[col].str.strip()
cleaned_df["order_date"] = pd.to_datetime(
    cleaned_df["order_date"],
    errors="coerce"
)
cleaned_df["ship_date"] = pd.to_datetime(
    cleaned_df["ship_date"],
    errors="coerce"
)
print("\n--- DATE CONVERSION CHECK ---")
print(cleaned_df[["order_date", "ship_date"]].dtypes)
print("\nInvalid dates:")
print(cleaned_df[["order_date", "ship_date"]].isnull().sum())
cleaned_df.to_csv(
    "output/cleaned_superstore.csv",
    index=False
)
print("\nPreliminary cleaned dataset saved successfully!")
print("Final shape:", cleaned_df.shape)
print("\n--- OUTLIER DETECTION ---")
numeric_columns = ["sales", "quantity", "discount", "profit"]
for col in numeric_columns:
    Q1 = cleaned_df[col].quantile(0.25)
    Q3 = cleaned_df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR
    outliers = cleaned_df[
        (cleaned_df[col] < lower_limit) |
        (cleaned_df[col] > upper_limit)
    ]
    print(f"\nColumn: {col}")
    print("Lower limit:", round(lower_limit, 2))
    print("Upper limit:", round(upper_limit, 2))
    print("Outlier count:", len(outliers))
print("\nOutlier detection completed!")
outlier_report = []
numeric_columns = ["sales", "quantity", "discount", "profit"]
for col in numeric_columns:
    Q1 = cleaned_df[col].quantile(0.25)
    Q3 = cleaned_df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR
    flag = (
        (cleaned_df[col] < lower_limit) |
        (cleaned_df[col] > upper_limit)
    )
    cleaned_df[col + "_outlier"] = flag
    outlier_report.append({
        "Column": col,
        "Lower Limit": lower_limit,
        "Upper Limit": upper_limit,
        "Outlier Count": flag.sum(),
        "Decision": "Retained and flagged for review"
    })
report_df = pd.DataFrame(outlier_report)
report_df.to_csv(
    "output/outlier_report.csv",
    index=False
)
cleaned_df.to_csv(
    "output/cleaned_superstore.csv",
    index=False
)
print("\n--- FINAL CLEANING SUMMARY ---")
print("Original records:", len(df))
print("Final records:", len(cleaned_df))
print("Missing values:", cleaned_df.isnull().sum().sum())
print("Duplicate rows:", cleaned_df.duplicated().sum())
print("\nOutlier report saved successfully!")
print("Final cleaned dataset saved successfully!")