---
https://drive.google.com/file/d/1xiRFCij1z3_PnW17DFc22iFKdUszpmPX/view?usp=sharing
# 🚗⚡ EV Market Analysis 2026

A Python data analysis project exploring the global Electric Vehicle (EV) market using a dataset of 2,000 EV models across 24 attributes.

---

## 📁 Project Structure

```
ev-market-analysis/
├── ev_market_analysis.py   # Main analysis script
├── ev_market_2026.csv      # Dataset (2000 rows × 24 columns)
├── README.md               # Project documentation
└── ev_charts/              # Generated chart outputs (PNG)
    ├── 01_brand_sales.png
    ├── 02_price_by_segment.png
    ├── 03_range_vs_battery.png
    ├── 04_correlation_heatmap.png
    ├── 05_body_type_count.png
    ├── 06_customer_rating_dist.png
    └── 07_rating_by_segment.png
```

---

## 📊 Dataset Overview

| Column | Description |
|--------|-------------|
| `brand` | EV manufacturer (e.g. Tesla, BYD, Volkswagen) |
| `model` | Model name |
| `year` | Model year (2020–2026) |
| `price_usd` | Price in USD |
| `battery_capacity_kwh` | Battery size in kWh |
| `range_miles` | Driving range in miles |
| `charging_speed_kw` | Max charging speed in kW |
| `acceleration_0_60_mph` | 0–60 mph time in seconds |
| `horsepower` | Motor horsepower |
| `market_segment` | Budget / Mid-range / Premium / Luxury |
| `annual_sales_units` | Total annual units sold |
| `customer_rating` | Customer rating (3.0–4.5) |

---

## 🔍 Analysis Sections

1. **Setup & Load** — Load CSV and configure chart settings
2. **Basic Exploration** — Column types, missing values, data preview
3. **Cleaning** — Strip whitespace from text columns
4. **Summary Statistics** — Mean, min, max, percentiles for all numeric columns
5. **Brand Analysis** — Top 10 brands by sales and average price
6. **Market Segment Analysis** — Price, range, and rating by segment
7. **Performance & Range** — Top 10 longest-range and fastest EVs
8. **Price Analysis** — Price band distribution (<$30k to >$100k)
9. **Sales & Ratings** — Best-selling and highest-rated models
10. **Correlation Analysis** — Relationships between key numeric features
11. **Visualizations** — 7 charts saved as PNG files

---

## 📈 Key Findings

- **Tesla dominates** total annual sales at ~100M units — nearly 2x BYD (#2)
- **Range is the #1 driver** of customer satisfaction (correlation: 0.67)
- **Battery capacity and range** are almost perfectly correlated (0.98)
- **Luxury EVs** have the highest customer ratings but the widest price spread
- **Price does not strongly predict satisfaction** — budget EVs rate only slightly lower
- **Trucks** are the most common EV body type in this dataset
- **Customer ratings** follow a bell curve (histogram) centered at a mean of 3.57, ranging from 3.0 to 4.5

---

## 📉 Charts Generated

| # | File | Type | Description |
|---|------|------|-------------|
| 1 | `01_brand_sales.png` | Bar Chart | Top 10 brands by total annual sales |
| 2 | `02_price_by_segment.png` | Box Plot | Price distribution per market segment |
| 3 | `03_range_vs_battery.png` | Scatter Plot | Battery capacity vs. driving range |
| 4 | `04_correlation_heatmap.png` | Heatmap | Correlation between key numeric features |
| 5 | `05_body_type_count.png` | Bar Chart | EV count by body type |
| 6 | `06_customer_rating_dist.png` | Histogram | Distribution of customer ratings |
| 7 | `07_rating_by_segment.png` | Bar Chart | Average customer rating by market segment |

---
