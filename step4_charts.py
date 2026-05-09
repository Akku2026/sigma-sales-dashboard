# ============================================================
# STEP 4: Build 4 Professional Charts
# ============================================================
# Charts we create:
#   Chart 1 — Sales & Profit by Category (grouped bar)
#   Chart 2 — Monthly Sales Trend (line chart)
#   Chart 3 — Profit by Region (horizontal bar with color)
#   Chart 4 — Discount vs Profit heatmap (sub-category level)
# All saved as PNG files ready for your PDF report.
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('superstore_clean.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])

# ── Style settings ─────────────────────────────────────────
plt.rcParams.update({
    'font.family':     'DejaVu Sans',
    'axes.spines.top':    False,
    'axes.spines.right':  False,
    'axes.grid':          True,
    'grid.alpha':         0.3,
    'grid.linestyle':     '--',
    'axes.labelsize':     11,
    'xtick.labelsize':    10,
    'ytick.labelsize':    10,
})

COLORS = {
    'blue':   '#2563EB',
    'green':  '#16A34A',
    'red':    '#DC2626',
    'orange': '#EA580C',
    'purple': '#7C3AED',
    'gray':   '#6B7280',
}

print("=" * 55)
print("  STEP 4: GENERATING CHARTS")
print("=" * 55)

# ══════════════════════════════════════════════════════════
# CHART 1: Sales & Profit by Category (Grouped Bar)
# ══════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(9, 5))

cat_data = df.groupby('Category')[['Sales', 'Profit']].sum().reset_index()
cat_data = cat_data.sort_values('Sales', ascending=False)

x     = np.arange(len(cat_data))
width = 0.35

bars1 = ax.bar(x - width/2, cat_data['Sales'],  width, label='Sales',
               color=COLORS['blue'],  alpha=0.85, zorder=3)
bars2 = ax.bar(x + width/2, cat_data['Profit'], width, label='Profit',
               color=COLORS['green'], alpha=0.85, zorder=3)

# Add value labels on top of bars
for bar in bars1:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3000,
            f'${bar.get_height()/1000:.0f}K',
            ha='center', va='bottom', fontsize=9, fontweight='bold', color=COLORS['blue'])

for bar in bars2:
    color = COLORS['green'] if bar.get_height() > 0 else COLORS['red']
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3000,
            f'${bar.get_height()/1000:.0f}K',
            ha='center', va='bottom', fontsize=9, fontweight='bold', color=color)

ax.set_xticks(x)
ax.set_xticklabels(cat_data['Category'], fontsize=11)
ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f'${v/1000:.0f}K'))
ax.set_title('Sales & Profit by Product Category', fontsize=14, fontweight='bold', pad=15)
ax.set_ylabel('Amount (USD)')
ax.legend(loc='upper right', framealpha=0.9)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig('chart1_category.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 1 saved: chart1_category.png")

# ══════════════════════════════════════════════════════════
# CHART 2: Monthly Sales Trend Over Years (Line Chart)
# ══════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(11, 5))

year_colors = {2014: COLORS['gray'], 2015: COLORS['orange'],
               2016: COLORS['purple'], 2017: COLORS['blue']}

month_order = ['Jan','Feb','Mar','Apr','May','Jun',
               'Jul','Aug','Sep','Oct','Nov','Dec']

for year in sorted(df['Order Year'].unique()):
    yr_data = df[df['Order Year'] == year].copy()
    monthly = yr_data.groupby('Order Month Name')['Sales'].sum()
    monthly = monthly.reindex(month_order).fillna(0)

    lw    = 2.5 if year == df['Order Year'].max() else 1.2
    alpha = 1.0 if year == df['Order Year'].max() else 0.5

    ax.plot(month_order, monthly.values,
            marker='o', markersize=5 if year == df['Order Year'].max() else 3,
            label=str(year),
            color=year_colors.get(year, COLORS['gray']),
            linewidth=lw, alpha=alpha, zorder=3)

ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f'${v/1000:.0f}K'))
ax.set_title('Monthly Sales Trend by Year', fontsize=14, fontweight='bold', pad=15)
ax.set_ylabel('Sales (USD)')
ax.set_xlabel('Month')
ax.legend(title='Year', loc='upper left', framealpha=0.9)
ax.set_axisbelow(True)

# Highlight November-December (holiday peak)
ax.axvspan(10, 11, alpha=0.07, color=COLORS['blue'], label='_nolegend_')
ax.text(10.5, ax.get_ylim()[1] * 0.92, 'Holiday\nPeak',
        ha='center', fontsize=8, color=COLORS['blue'], alpha=0.7)

plt.tight_layout()
plt.savefig('chart2_monthly_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 2 saved: chart2_monthly_trend.png")

# ══════════════════════════════════════════════════════════
# CHART 3: Profit by Region (Horizontal Bar with Color)
# ══════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(8, 5))

reg = df.groupby('Region').agg(
    Profit = ('Profit', 'sum'),
    Sales  = ('Sales',  'sum')
).reset_index().sort_values('Profit', ascending=True)

bar_colors = [COLORS['red'] if p < 0 else COLORS['green'] for p in reg['Profit']]

bars = ax.barh(reg['Region'], reg['Profit'], color=bar_colors, alpha=0.85,
               edgecolor='white', linewidth=0.5, zorder=3)

# Add profit margin label
for i, (_, row) in enumerate(reg.iterrows()):
    margin = row['Profit'] / row['Sales'] * 100
    x_pos  = row['Profit'] + (max(reg['Profit']) * 0.02)
    color  = COLORS['green'] if row['Profit'] > 0 else COLORS['red']
    ax.text(x_pos, i, f'  ${row["Profit"]/1000:.1f}K  ({margin:.1f}%)',
            va='center', fontsize=10, fontweight='bold', color=color)

ax.axvline(0, color='black', linewidth=0.8, alpha=0.4)
ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f'${v/1000:.0f}K'))
ax.set_title('Total Profit by Region', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Profit (USD)')
ax.set_axisbelow(True)
# Extend x-axis for labels
ax.set_xlim(left=min(reg['Profit']) * 1.1,
            right=max(reg['Profit']) * 1.45)

plt.tight_layout()
plt.savefig('chart3_region_profit.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 3 saved: chart3_region_profit.png")

# ══════════════════════════════════════════════════════════
# CHART 4: Profit by Sub-Category (Heatmap-style bar)
# ══════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(10, 7))

sub = df.groupby('Sub-Category')['Profit'].sum() \
        .reset_index().sort_values('Profit', ascending=True)

bar_colors = [COLORS['red'] if p < 0 else COLORS['blue'] for p in sub['Profit']]

bars = ax.barh(sub['Sub-Category'], sub['Profit'],
               color=bar_colors, alpha=0.85,
               edgecolor='white', linewidth=0.4, zorder=3)

ax.axvline(0, color='black', linewidth=1, alpha=0.5)
ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f'${v/1000:.0f}K'))
ax.set_title('Profit by Sub-Category\n(Red = Loss-making, Blue = Profitable)',
             fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel('Total Profit (USD)')
ax.set_axisbelow(True)

# Annotate values
for bar, val in zip(bars, sub['Profit']):
    x_off = 500 if val >= 0 else -500
    ha    = 'left' if val >= 0 else 'right'
    ax.text(val + x_off, bar.get_y() + bar.get_height()/2,
            f'${val/1000:.1f}K', va='center', ha=ha, fontsize=8.5)

plt.tight_layout()
plt.savefig('chart4_subcategory_profit.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 4 saved: chart4_subcategory_profit.png")

print("\n✓ Step 4 complete — all 4 charts saved!\n")
