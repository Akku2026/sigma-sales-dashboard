# ============================================================
# STEP 2: Clean the Dataset
# ============================================================
# What we do here:
#   - Fix date columns (Order Date, Ship Date)
#   - Add useful calculated columns
#   - Handle duplicates
#   - Save the cleaned file for the next steps
# ============================================================

import pandas as pd
import numpy as np

# Load raw data
df = pd.read_csv('superstore.csv', encoding='latin-1')

print("=" * 55)
print("  STEP 2: DATA CLEANING")
print("=" * 55)

# ── 1. Fix date columns ─────────────────────────────────────
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date']  = pd.to_datetime(df['Ship Date'])
print("\n✓ Dates converted to datetime format")

# ── 2. Extract useful time features ────────────────────────
df['Order Year']    = df['Order Date'].dt.year
df['Order Month']   = df['Order Date'].dt.month
df['Order Month Name'] = df['Order Date'].dt.strftime('%b')   # Jan, Feb, ...
df['Order Quarter'] = df['Order Date'].dt.quarter
df['Days to Ship']  = (df['Ship Date'] - df['Order Date']).dt.days
print("✓ Extracted: Year, Month, Quarter, Days to Ship")

# ── 3. Add Profit Margin column ────────────────────────────
# Avoid division by zero
df['Profit Margin (%)'] = np.where(
    df['Sales'] != 0,
    (df['Profit'] / df['Sales'] * 100).round(2),
    0
)
print("✓ Added: Profit Margin (%)")

# ── 4. Drop exact duplicate rows ──────────────────────────
before = len(df)
df.drop_duplicates(inplace=True)
after = len(df)
print(f"✓ Removed {before - after} duplicate rows ({after:,} rows remain)")

# ── 5. Confirm no missing values in key columns ───────────
key_cols = ['Sales', 'Profit', 'Quantity', 'Category', 'Region', 'Order Date']
missing = df[key_cols].isnull().sum()
if missing.sum() == 0:
    print("✓ No missing values in key columns")
else:
    print("  Missing values found:")
    print(missing[missing > 0])

# ── 6. Save cleaned dataset ────────────────────────────────
df.to_csv('superstore_clean.csv', index=False)
print("\n✓ Cleaned dataset saved as: superstore_clean.csv")

# ── Quick summary ─────────────────────────────────────────
print("\n── Cleaned Dataset Summary ──────────────────────────")
print(f"  Rows           : {len(df):,}")
print(f"  Columns        : {len(df.columns)}")
print(f"  Date range     : {df['Order Date'].min().date()} → {df['Order Date'].max().date()}")
print(f"  Total Sales    : ₹{df['Sales'].sum():,.0f}")
print(f"  Total Profit   : ₹{df['Profit'].sum():,.0f}")
print(f"  Avg Profit Margin: {df['Profit Margin (%)'].mean():.1f}%")
print(f"  Avg Days to Ship : {df['Days to Ship'].mean():.1f} days")

print("\n✓ Step 2 complete. Ready for analysis!\n")
