
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pandas as pd, numpy as np
import sprk_dashboard as sd

INPUT_PATH = '/content/sprk/sprk-7166/input/global_superstore_2016__1_.xlsx'

# Load data

df = pd.read_excel(INPUT_PATH, sheet_name='Orders')

# Clean data: no missing values in key columns, keep as is

# KPIs
kpis = [
    ("Total Sales", f"${df['Sales'].sum():,.0f}"),
    ("Total Profit", f"${df['Profit'].sum():,.0f}"),
    ("Average Discount", f"{df['Discount'].mean()*100:.1f}%"),
    ("Total Quantity Sold", f"{df['Quantity'].sum():,}"),
    ("Total Orders", f"{df['Order ID'].nunique():,}")
]

# Insights
insights = [
    f"Top Category by Sales: {df.groupby('Category')['Sales'].sum().idxmax()} with ${df.groupby('Category')['Sales'].sum().max():,.0f}",
    f"Most Profitable Segment: {df.groupby('Segment')['Profit'].sum().idxmax()} with ${df.groupby('Segment')['Profit'].sum().max():,.0f}",
    f"Region with Highest Sales: {df.groupby('Region')['Sales'].sum().idxmax()} with ${df.groupby('Region')['Sales'].sum().max():,.0f}",
    f"Most Used Ship Mode: {df['Ship Mode'].value_counts().idxmax()} with {df['Ship Mode'].value_counts().max():,} orders",
    f"Order Priority with Highest Average Profit: {df.groupby('Order Priority')['Profit'].mean().idxmax()} with ${df.groupby('Order Priority')['Profit'].mean().max():,.0f} average profit"
]

# Prepare columns for reports
# Report 1: Sales by Sub-Category filtered by Region
report1 = sd.bar_report(df, x='Sub-Category', y='Sales', agg='sum', filter_col='Region', title='Sales by Sub-Category', caption='Filtered by Region')

# Report 2: Profit by Segment filtered by Category
report2 = sd.bar_report(df, x='Segment', y='Profit', agg='sum', filter_col='Category', title='Profit by Segment', caption='Filtered by Category')

# Build dashboard

title = "Global Superstore 2016 Sales and Profit Analysis"
subtitle = "Interactive dashboard with sales and profit insights"

info = sd.build_dashboard(os.path.join(HERE, 'report.html'), title, subtitle, kpis, [report1, report2], insights, df)
print(info)
