# ============================================================
# STEP 1: Load & Explore the Dataset
# ============================================================
# Dataset: Superstore Sales
# Download from: https://www.kaggle.com/datasets/vivek468/superstore-dataset-final
# Save the file as 'superstore.csv' in the same folder as this script
# ============================================================

import pandas as pd
import numpy as np

# --- Load the dataset ---
df = pd.read_csv('/Users/akshitdhaka/Downloads/Projectsigma/superstore.csv', encoding='latin-1')
print("=" * 55)
print("  SUPERSTORE SALES DATASET — FIRST LOOK")
print("=" * 55)

# Shape
print(f"\n Total rows    : {df.shape[0]:,}")
print(f" Total columns : {df.shape[1]}")

# Column names
print("\n Columns:")
for col in df.columns:
    print(f"   • {col}")

# Data types
print("\n Data Types:")
print(df.dtypes)

# First 5 rows
print("\n First 5 Rows:")
print(df.head())

# Basic statistics for numeric columns
print("\n Basic Statistics:")
print(df[['Sales', 'Profit', 'Quantity', 'Discount']].describe().round(2))

# Check for missing values
print("\n Missing Values:")
missing = df.isnull().sum()
missing = missing[missing > 0]
if missing.empty:
    print("   ✓ No missing values found!")
else:
    print(missing)

# Check for duplicates
dupes = df.duplicated().sum()
print(f"\n Duplicate Rows: {dupes}")

print("\n✓ Step 1 complete. Your dataset is loaded successfully.\n")
