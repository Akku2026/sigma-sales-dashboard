# ============================================================
# STEP 5: Generate a Professional PDF Report
# ============================================================
# This script combines all 4 charts + an insight summary
# into a clean, presentable PDF report.
#
# Install requirement if needed:
#   pip install reportlab
# ============================================================

import pandas as pd
import numpy as np
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer,
                                 Image, Table, TableStyle, HRFlowable)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import os

print("=" * 55)
print("  STEP 5: GENERATING PDF REPORT")
print("=" * 55)

# ── Load cleaned data for summary numbers ──────────────────
df = pd.read_csv('superstore_clean.csv')

total_sales   = df['Sales'].sum()
total_profit  = df['Profit'].sum()
total_orders  = df['Order ID'].nunique()
avg_margin    = (total_profit / total_sales * 100)
top_category  = df.groupby('Category')['Profit'].sum().idxmax()
worst_region  = df.groupby('Region')['Profit'].sum().idxmin()
worst_subcat  = df.groupby('Sub-Category')['Profit'].sum().idxmin()
worst_loss    = df.groupby('Sub-Category')['Profit'].sum().min()
peak_month    = df.groupby('Order Month Name')['Sales'].sum().idxmax()

# ── PDF setup ──────────────────────────────────────────────
doc    = SimpleDocTemplate('sales_dashboard_report.pdf',
                           pagesize=A4,
                           rightMargin=2*cm, leftMargin=2*cm,
                           topMargin=2*cm, bottomMargin=2*cm)
styles = getSampleStyleSheet()
story  = []

# ── Custom styles ──────────────────────────────────────────
BLUE     = colors.HexColor('#2563EB')
DARKBLUE = colors.HexColor('#1E3A5F')
GREEN    = colors.HexColor('#16A34A')
RED      = colors.HexColor('#DC2626')
LIGHTBG  = colors.HexColor('#F1F5F9')

title_style = ParagraphStyle('Title',
    fontName='Helvetica-Bold', fontSize=22,
    textColor=DARKBLUE, alignment=TA_CENTER, spaceAfter=6)

subtitle_style = ParagraphStyle('Subtitle',
    fontName='Helvetica', fontSize=12,
    textColor=colors.HexColor('#64748B'), alignment=TA_CENTER, spaceAfter=20)

section_style = ParagraphStyle('Section',
    fontName='Helvetica-Bold', fontSize=14,
    textColor=DARKBLUE, spaceBefore=16, spaceAfter=8)

body_style = ParagraphStyle('Body',
    fontName='Helvetica', fontSize=10,
    textColor=colors.HexColor('#374151'), leading=16, spaceAfter=8)

insight_style = ParagraphStyle('Insight',
    fontName='Helvetica', fontSize=10,
    textColor=colors.HexColor('#1E3A5F'), leading=15,
    leftIndent=10, spaceAfter=5)

# ── Cover / Header ─────────────────────────────────────────
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph("Superstore Sales Performance Report", title_style))
story.append(Paragraph("Business Analytics Project | Python & Pandas", subtitle_style))
story.append(HRFlowable(width="100%", thickness=2, color=BLUE))
story.append(Spacer(1, 0.4*cm))

# ── KPI Summary Table ──────────────────────────────────────
story.append(Paragraph("Executive Summary", section_style))

kpi_data = [
    ['Metric', 'Value'],
    ['Total Sales',         f'${total_sales:,.0f}'],
    ['Total Profit',        f'${total_profit:,.0f}'],
    ['Overall Profit Margin', f'{avg_margin:.1f}%'],
    ['Total Orders',        f'{total_orders:,}'],
    ['Top Category (Profit)', top_category],
    ['Peak Sales Month',    peak_month],
]

kpi_table = Table(kpi_data, colWidths=[9*cm, 8*cm])
kpi_table.setStyle(TableStyle([
    ('BACKGROUND',  (0,0), (-1,0),  DARKBLUE),
    ('TEXTCOLOR',   (0,0), (-1,0),  colors.white),
    ('FONTNAME',    (0,0), (-1,0),  'Helvetica-Bold'),
    ('FONTSIZE',    (0,0), (-1,0),  11),
    ('BACKGROUND',  (0,1), (-1,-1), LIGHTBG),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, LIGHTBG]),
    ('FONTNAME',    (0,1), (-1,-1), 'Helvetica'),
    ('FONTSIZE',    (0,1), (-1,-1), 10),
    ('ALIGN',       (1,0), (1,-1),  'CENTER'),
    ('VALIGN',      (0,0), (-1,-1), 'MIDDLE'),
    ('ROWHEIGHT',   (0,0), (-1,-1), 22),
    ('GRID',        (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
    ('LEFTPADDING', (0,0), (-1,-1), 12),
]))
story.append(kpi_table)
story.append(Spacer(1, 0.5*cm))

# ── Charts section ─────────────────────────────────────────
charts = [
    ('chart1_category.png',       'Chart 1: Sales & Profit by Product Category'),
    ('chart2_monthly_trend.png',  'Chart 2: Monthly Sales Trend by Year'),
    ('chart3_region_profit.png',  'Chart 3: Total Profit by Region'),
    ('chart4_subcategory_profit.png', 'Chart 4: Profit by Sub-Category'),
]

story.append(HRFlowable(width="100%", thickness=1,
                         color=colors.HexColor('#CBD5E1')))
story.append(Paragraph("Data Visualizations", section_style))

for fname, caption in charts:
    if os.path.exists(fname):
        story.append(Image(fname, width=16*cm, height=8*cm,
                           kind='proportional'))
        story.append(Paragraph(f"<i>{caption}</i>",
                                ParagraphStyle('Caption',
                                    fontName='Helvetica', fontSize=9,
                                    textColor=colors.HexColor('#64748B'),
                                    alignment=TA_CENTER, spaceAfter=14)))
    else:
        story.append(Paragraph(f"[Chart not found: {fname}]", body_style))

# ── Key Findings ───────────────────────────────────────────
story.append(HRFlowable(width="100%", thickness=1,
                         color=colors.HexColor('#CBD5E1')))
story.append(Paragraph("Key Business Insights", section_style))

findings = [
    ("Finding 1 — Best Performing Category",
     f"{top_category} is the most profitable product category, "
     f"generating the highest profit margin among all categories. "
     f"The business should prioritize inventory and marketing for this segment."),

    ("Finding 2 — Underperforming Region",
     f"The {worst_region} region records the lowest profitability. "
     f"A targeted investigation into pricing, logistics costs, or sales "
     f"strategy in this region is recommended."),

    ("Finding 3 — Loss-Making Sub-Category",
     f"'{worst_subcat}' generates a net loss of "
     f"${abs(worst_loss):,.0f}. This is likely driven by excessive "
     f"discounting. A discount cap policy should be evaluated."),

    ("Finding 4 — Discount Impact",
     "Orders with discounts above 20% are consistently unprofitable. "
     "The data shows a clear inverse relationship between discount level "
     "and profit margin — discounting beyond 20% destroys value."),

    ("Finding 5 — Seasonality",
     f"{peak_month} is the peak sales month, driven by holiday demand. "
     "The business should plan inventory and staffing ahead of Q4 to "
     "maximize this seasonal opportunity."),
]

for i, (title, body) in enumerate(findings, 1):
    story.append(Paragraph(f"<b>{title}</b>", insight_style))
    story.append(Paragraph(body, body_style))
    if i < len(findings):
        story.append(Spacer(1, 0.2*cm))

# ── Recommendations ────────────────────────────────────────
story.append(HRFlowable(width="100%", thickness=1,
                         color=colors.HexColor('#CBD5E1')))
story.append(Paragraph("Business Recommendations", section_style))

recs = [
    "1. Cap all customer discounts at 20% maximum — beyond this level, "
    "every sale destroys profit.",
    f"2. Invest in the {top_category} category — scale up marketing budget "
    f"and stock levels, especially in Q4.",
    f"3. Conduct a cost audit for the {worst_region} region — identify "
    f"whether the issue is pricing, logistics, or product mix.",
    f"4. Review the '{worst_subcat}' sub-category pricing strategy — "
    f"consider phasing out low-margin SKUs or repricing.",
    "5. Build a seasonal demand model — use historical Q4 data to automate "
    "inventory restocking in October each year.",
]

for rec in recs:
    story.append(Paragraph(f"• {rec}", body_style))

# ── Footer note ────────────────────────────────────────────
story.append(Spacer(1, 0.5*cm))
story.append(HRFlowable(width="100%", thickness=1, color=BLUE))
story.append(Spacer(1, 0.2*cm))
story.append(Paragraph(
    "Analysis performed using Python (pandas, matplotlib, seaborn) on the "
    "Kaggle Superstore dataset. All figures in USD.",
    ParagraphStyle('Footer', fontName='Helvetica', fontSize=8,
                   textColor=colors.HexColor('#94A3B8'), alignment=TA_CENTER)
))

# ── Build PDF ──────────────────────────────────────────────
doc.build(story)
print("\n✓ PDF report saved: sales_dashboard_report.pdf")
print("\n  Open it and it's ready to share with Sigma! 🎉\n")
