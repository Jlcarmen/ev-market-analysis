"""
EV Market 2026 — Data Analysis Script
Dataset: ev_market_2026.csv
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from pathlib import Path

# ── 1. Setup & Load 

DATA_PATH  = "ev_market_2026.csv"   # adjust path if needed — place the CSV in the same folder as this script
OUTPUT_DIR = Path(__file__).parent / "ev_charts"
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="tab10")
plt.rcParams.update({"figure.dpi": 120, "figure.figsize": (10, 5)})

df = pd.read_csv(DATA_PATH)
print(f"Loaded: {df.shape[0]:,} rows × {df.shape[1]} columns\n")

# ── 2. Basic Exploration 

print("=== Column Overview ===")
print(df.dtypes.to_string())
print("\n=== Missing Values ===")
missing = df.isnull().sum()
print(missing[missing > 0].to_string() if missing.any() else "No missing values.")
print("\n=== First 5 Rows ===")
print(df.head().to_string())

# ── 3. Cleaning & Type Fixes 

# Ensure string columns are lowercase-stripped for consistency
str_cols = ["brand", "model", "variant", "drive_type",
            "body_type", "country_of_origin", "market_segment"]
for col in str_cols:
    df[col] = df[col].astype(str).str.strip()

# ── 4. Summary Statistics 

print("\n=== Numeric Summary ===")
numeric_summary = df.describe().round(2)
print(numeric_summary.to_string())

# ── 5. Brand-level Analysis 

print("\n=== Top 10 Brands by Total Annual Sales ===")
brand_sales = (
    df.groupby("brand")["annual_sales_units"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print(brand_sales.to_string())

print("\n=== Average Price by Brand (top 10 by count) ===")
brand_avg_price = (
    df.groupby("brand")["price_usd"]
    .agg(["mean", "median", "count"])
    .sort_values("count", ascending=False)
    .head(10)
    .round(0)
)
print(brand_avg_price.to_string())

# ── 6. Market Segment Analysis 

print("\n=== Market Segment — Avg Price, Range, Customer Rating ===")
seg_summary = (
    df.groupby("market_segment")
    .agg(
        avg_price      = ("price_usd",        "mean"),
        avg_range_mi   = ("range_miles",       "mean"),
        avg_rating     = ("customer_rating",   "mean"),
        total_sales    = ("annual_sales_units","sum"),
        model_count    = ("model",             "count"),
    )
    .round(2)
    .sort_values("avg_price")
)
print(seg_summary.to_string())

# ── 7. Performance & Range Analysis 

print("\n=== Top 10 Longest-Range EVs ===")
top_range = (
    df[["brand", "model", "variant", "range_miles", "price_usd"]]
    .sort_values("range_miles", ascending=False)
    .head(10)
    .reset_index(drop=True)
)
print(top_range.to_string())

print("\n=== Top 10 Fastest 0-60 mph EVs ===")
top_speed = (
    df[["brand", "model", "variant", "acceleration_0_60_mph", "price_usd"]]
    .sort_values("acceleration_0_60_mph")
    .head(10)
    .reset_index(drop=True)
)
print(top_speed.to_string())

print("\n=== Drive Type Distribution ===")
print(df["drive_type"].value_counts().to_string())

# ── 8. Price Analysis 

print("\n=== Price Bands ===")
bins   = [0, 30_000, 50_000, 75_000, 100_000, np.inf]
labels = ["<$30k", "$30–50k", "$50–75k", "$75–100k", ">$100k"]
df["price_band"] = pd.cut(df["price_usd"], bins=bins, labels=labels)
print(df["price_band"].value_counts().sort_index().to_string())

# ── 9. Sales & Customer Rating

print("\n=== Best-Selling Models (top 10) ===")
top_models = (
    df[["brand", "model", "market_segment", "annual_sales_units", "customer_rating"]]
    .sort_values("annual_sales_units", ascending=False)
    .head(10)
    .reset_index(drop=True)
)
print(top_models.to_string())

print("\n=== Highest Customer-Rated Models (min 10 entries) ===")
rated = (
    df.groupby(["brand", "model"])
    .agg(avg_rating=("customer_rating", "mean"), count=("customer_rating", "size"))
    .query("count >= 10")
    .sort_values("avg_rating", ascending=False)
    .head(10)
    .round(3)
)
print(rated.to_string())

# ── 10. Correlation Analysis

num_cols = [
    "price_usd", "battery_capacity_kwh", "range_miles",
    "charging_speed_kw", "acceleration_0_60_mph", "horsepower",
    "annual_sales_units", "customer_rating",
]
corr = df[num_cols].corr().round(3)
print("\n=== Correlation Matrix (key numerics) ===")
print(corr.to_string())

# ── 11. Visualizations 

# --- 11a. Top 10 Brands by Sales ---
fig, ax = plt.subplots()
brand_sales.sort_values().plot.barh(ax=ax, color=sns.color_palette("tab10", 10))
ax.set_title("Top 10 EV Brands by Total Annual Sales")
ax.set_xlabel("Annual Sales Units")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "01_brand_sales.png")
plt.close()
print("Saved: 01_brand_sales.png")

# --- 11b. Price Distribution by Market Segment ---
fig, ax = plt.subplots()
df.boxplot(column="price_usd", by="market_segment", ax=ax, patch_artist=True)
ax.set_title("Price Distribution by Market Segment")
ax.set_xlabel("Market Segment")
ax.set_ylabel("Price (USD)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.suptitle("")
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "02_price_by_segment.png")
plt.close()
print("Saved: 02_price_by_segment.png")

# --- 11c. Range vs. Battery Capacity (scatter) ---
fig, ax = plt.subplots()
for seg, grp in df.groupby("market_segment"):
    ax.scatter(grp["battery_capacity_kwh"], grp["range_miles"],
               label=seg, alpha=0.5, s=20)
ax.set_title("Battery Capacity vs. Range")
ax.set_xlabel("Battery Capacity (kWh)")
ax.set_ylabel("Range (miles)")
ax.legend(title="Segment", fontsize=8)
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "03_range_vs_battery.png")
plt.close()
print("Saved: 03_range_vs_battery.png")

# --- 11d. Correlation Heatmap ---
fig, ax = plt.subplots(figsize=(9, 7))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            center=0, linewidths=0.4, ax=ax)
ax.set_title("Correlation Heatmap — Key Numeric Features")
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "04_correlation_heatmap.png")
plt.close()
print("Saved: 04_correlation_heatmap.png")

# --- 11e. Body Type Count ---
fig, ax = plt.subplots(figsize=(7, 4))
df["body_type"].value_counts().plot.bar(ax=ax, color=sns.color_palette("Set2", 6))
ax.set_title("EV Count by Body Type")
ax.set_xlabel("Body Type")
ax.set_ylabel("Count")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "05_body_type_count.png")
plt.close()
print("Saved: 05_body_type_count.png")

# --- 11f. Customer Rating Distribution ---
fig, ax = plt.subplots()
df["customer_rating"].plot.hist(bins=30, ax=ax, edgecolor="white",
                                 color=sns.color_palette("tab10")[2])
ax.axvline(df["customer_rating"].mean(), color="red", linestyle="--",
           label=f"Mean: {df['customer_rating'].mean():.2f}")
ax.set_title("Customer Rating Distribution")
ax.set_xlabel("Customer Rating")
ax.set_ylabel("Frequency")
ax.legend()
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "06_customer_rating_dist.png")
plt.close()
print("Saved: 06_customer_rating_dist.png")

# --- 11g. Avg Customer Rating by Market Segment ---
fig, ax = plt.subplots(figsize=(7, 4))
rating_seg = (
    df.groupby("market_segment")["customer_rating"]
    .mean()
    .sort_values(ascending=False)
)
rating_seg.plot.bar(ax=ax, color=sns.color_palette("Paired", len(rating_seg)))
ax.set_title("Average Customer Rating by Market Segment")
ax.set_xlabel("Market Segment")
ax.set_ylabel("Avg Rating")
ax.set_ylim(3, 4)
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
fig.savefig(OUTPUT_DIR / "07_rating_by_segment.png")
plt.close()
print("Saved: 07_rating_by_segment.png")

print(f"\n✅ All charts saved to ./{OUTPUT_DIR}/")
print("Analysis complete.")
