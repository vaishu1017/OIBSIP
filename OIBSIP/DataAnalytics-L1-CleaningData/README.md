 Data Cleaning – Superstore Dataset

1. Project Overview
This project focuses on cleaning and preparing the Sample Superstore dataset using Python and Pandas.

The main objective is to improve data quality by checking missing values, duplicate records, inconsistent column names, date formats, and outliers.

2. Dataset Description
- Dataset: Sample Superstore
- Original records: 9,994
- Original columns: 21
- File format: CSV

3. Tools and Technologies
- Python
- Pandas
- NumPy
- Visual Studio Code

4. Data Cleaning Steps

1. Loaded the dataset using Pandas.
2. Checked the dataset structure and data types.
3. Identified missing values.
4. Checked and verified duplicate records.
5. Standardized column names into lowercase with underscores.
6. Removed unnecessary leading and trailing whitespace from text columns.
7. Converted Order Date and Ship Date into datetime format.
8. Detected outliers using the Interquartile Range (IQR) method.
9. Retained and flagged outliers for further review instead of deleting potentially valid transactions.
10. Exported the cleaned dataset and outlier report as CSV files.

5. Before and After Summary

| Check | Result |
|---|---:|
| Original records | 9,994 |
| Final records | 9,994 |
| Missing values | 0 |
| Duplicate records | 0 |
| Invalid order dates | 0 |
| Invalid shipping dates | 0 |

6. Outlier Detection

The IQR method was used to detect unusual values in Sales, Quantity, Discount, and Profit.

Detected outliers:
- Sales: 1,167
- Quantity: 170
- Discount: 856
- Profit: 1,881

Outliers were retained and flagged because unusual values may represent valid business transactions.

7. Project Outputs

- `cleaned_superstore.csv` – Cleaned dataset with outlier flags.
- `outlier_report.csv` – Outlier detection summary.

8. How to Run the Project

Install the required libraries:

```bash
py -m pip install pandas numpy
```

Run the Python script:

```bash
py cleaning_data.py
```

9. Conclusion

The Superstore dataset was inspected and cleaned successfully. Column names and date formats were standardized, and outliers were identified and flagged. The cleaned dataset and outlier report were exported for further analysis.