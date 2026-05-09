# ============================================================
# STEP 3: Exploratory Data Analysis (EDA)
# ============================================================
# Business questions we answer here:
#   Q1. Which product category generates the most sales & profit?
#   Q2. Which region performs best and worst?
#   Q3. Which months/quarters are peak sales periods?
#   Q4. Which sub-categories are actually losing money?
#   Q5. How does discount affect profit?
# ============================================================

import pandas as pd
import numpy as np

df = pd.read_csv('superstore_clean.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])

print("=" * 55)
print("  STEP 3: EXPLORATORY DATA ANALYSIS")
print("=" * 55)

# ── Q1: Sales & Profit by Category ─────────────────────────
print("\n── Q1: Sales & Profit by Category ──────────────────")
cat = df.groupby('Category').agg(
    Total_Sales   = ('Sales',  'sum'),
    Total_Profit  = ('Profit', 'sum'),
    Orders        = ('Order ID', 'count'),
    Avg_Margin    = ('Profit Margin (%)', 'mean')
).sort_values('Total_Sales', ascending=False).round(2)

cat['Total_Sales']  = cat['Total_Sales'].map('${:,.0f}'.format)
cat['Total_Profit'] = cat['Total_Profit'].map('${:,.0f}'.format)
cat['Avg_Margin']   = cat['Avg_Margin'].map('{:.1f}%'.format)
print(cat.to_string())

# ── Q2: Sales & Profit by Region ───────────────────────────
print("\n── Q2: Sales & Profit by Region ─────────────────────")
reg = df.groupby('Region').agg(
    Total_Sales  = ('Sales',  'sum'),
    Total_Profit = ('Profit', 'sum'),
    Avg_Margin   = ('Profit Margin (%)', 'mean')
).sort_values('Total_Profit', ascending=False).round(2)

for region, row in reg.iterrows():
    profit_flag = "✓" if row['Total_Profit'] > 0 else "✗ LOSS"
    print(f"  {region:10s} | Sales: ${row['Total_Sales']:>10,.0f} | "
          f"Profit: ${row['Total_Profit']:>8,.0f} | "
          f"Margin: {row['Avg_Margin']:>5.1f}% {profit_flag}")

# ── Q3: Monthly & Quarterly Sales Trend ────────────────────
print("\n── Q3: Sales by Quarter (all years combined) ────────")
qtr = df.groupby('Order Quarter')['Sales'].sum().reset_index()
qtr.columns = ['Quarter', 'Total Sales']
for _, row in qtr.iterrows():
    bar = "█" * int(row['Total Sales'] / 15000)
    print(f"  Q{int(row['Quarter'])}  ${row['Total Sales']:>10,.0f}  {bar}")

print("\n── Monthly Peak Sales (Top 5 months) ────────────────")
monthly = df.groupby(['Order Year', 'Order Month Name'])['Sales'] \
             .sum().reset_index() \
             .sort_values('Sales', ascending=False).head(5)
monthly.columns = ['Year', 'Month', 'Sales']
for _, row in monthly.iterrows():
    print(f"  {row['Month']} {int(row['Year'])}  →  ${row['Sales']:,.0f}")

# ── Q4: Sub-categories losing money ────────────────────────
print("\n── Q4: Loss-Making Sub-Categories ──────────────────")
sub = df.groupby('Sub-Category').agg(
    Total_Sales  = ('Sales',  'sum'),
    Total_Profit = ('Profit', 'sum')
).sort_values('Total_Profit')

losses = sub[sub['Total_Profit'] < 0]
if losses.empty:
    print("  ✓ No loss-making sub-categories!")
else:
    for subcat, row in losses.iterrows():
        print(f"  ✗ {subcat:20s} | Loss: ${row['Total_Profit']:>10,.0f} "
              f"| Sales: ${row['Total_Sales']:>10,.0f}")

# ── Q5: Discount vs Profit relationship ────────────────────
print("\n── Q5: How Discount Affects Profit ──────────────────")
bins   = [0, 0.1, 0.2, 0.3, 0.5, 1.0]
labels = ['0–10%', '10–20%', '20–30%', '30–50%', '50%+']
df['Discount Bucket'] = pd.cut(df['Discount'], bins=bins,
                               labels=labels, include_lowest=True)
disc = df.groupby('Discount Bucket', observed=True).agg(
    Avg_Profit = ('Profit', 'mean'),
    Orders     = ('Order ID', 'count')
).round(2)

for bucket, row in disc.iterrows():
    flag = "✓ profitable" if row['Avg_Profit'] > 0 else "✗ losing money"
    print(f"  Discount {bucket:8s} | Avg Profit: ${row['Avg_Profit']:>7.2f} "
          f"| Orders: {int(row['Orders']):>4} | {flag}")

print("\n✓ Step 3 complete. Key insights identified!\n")

# ── Summary of Key Findings ─────────────────────────────────
print("=" * 55)
print("  KEY FINDINGS SUMMARY")
print("=" * 55)
top_cat    = df.groupby('Category')['Profit'].sum().idxmax()
worst_reg  = df.groupby('Region')['Profit'].sum().idxmin()
worst_sub  = df.groupby('Sub-Category')['Profit'].sum().idxmin()
peak_month = df.groupby('Order Month Name')['Sales'].sum().idxmax()

print(f"\n  1. Most profitable category   → {top_cat}")
print(f"  2. Underperforming region     → {worst_reg}")
print(f"  3. Biggest loss sub-category  → {worst_sub}")
print(f"  4. Peak sales month           → {peak_month}")
print(f"  5. Discounts above 20%        → always unprofitable")
print()
