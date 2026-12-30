# Sales Data Analysis Report (Week 3 Assignment)

## 1. Executive Summary

This report summarizes an exploratory and quantitative analysis of `sales_data.csv` using **Python** and **pandas**. The dataset contains **100 daily sales transactions** from **January 1, 2024 to April 9, 2024** across **5 product categories** and **4 sales regions**.

### Key Performance Metrics

| Metric | Value |
| :--- | :--- |
| **Date Range** | `2024-01-01` to `2024-04-09` (100 days) |
| **Total Transactions** | `100` |
| **Total Units Sold** | `478` (Average `4.78` units/order) |
| **Total Revenue** | `Rs. 12,365,048.00` |
| **Average Order Value (Mean)** | `Rs. 123,650.48` |
| **Median Order Value** | `Rs. 97,955.50` |
| **Highest Single Transaction** | `Rs. 373,932.00` (Phone — `CUST016`, South, `2024-01-16`) |
| **Lowest Single Transaction** | `Rs. 6,540.00` (Tablet — `CUST054`, North, `2024-02-23`) |
| **Best-Selling Product (Revenue & Units)** | **Laptop** (`Rs. 3,889,210` | `31.45%` share | `136` units) |
| **Top-Performing Region** | **North** (`Rs. 3,983,635` | `32.22%` share) |
| **Strongest Month** | **March 2024** (`Rs. 4,485,006` | `36.27%` share) |

---

## 2. Dataset Overview & Data Cleaning

### Structure
- **Shape:** `100 rows × 7 columns`
- **Columns:** `Date`, `Product`, `Quantity`, `Price`, `Customer_ID`, `Region`, `Total_Sales`

### Data Quality & Cleaning Steps (`sales_analysis.py`)
1. **Data Type Verification & Recovery (Pre-Filter):** Verifies expected column types before dropping anything — strips formatting/currency characters to recover numeric values stored as text, parses mixed date formats with `pd.to_datetime(..., format='mixed', errors='coerce')`, and trims accidental whitespace from text columns.
2. **Exact Algebraic Recovery (2-of-3 Rule):** Rather than guessing missing numbers with a global median (which can distort skewed, multi-product pricing), any missing field among `Quantity`, `Price`, and `Total_Sales` is recovered exactly from the other two via `Total_Sales = Quantity * Price`.
3. **Quarantine Unrecoverable Rows:** Any row still missing `Date` or missing 2+ of `(Quantity, Price, Total_Sales)` is separated into `quarantined_df` (and exported to `quarantined_rows.csv` when non-empty) for investigation with the data source rather than polluting analysis. Non-critical missing text fields (`Product`, `Region`, `Customer_ID`) are labeled `'Unknown'`.
4. **Duplicate Removal & Integrity Verification:** Checked with `.duplicated().sum()` and `.drop_duplicates()` (**0 duplicates** found), and verified `Quantity * Price == Total_Sales` across all 100 transactions (**0 mismatches**, **0 missing values**, **0 quarantined rows**).

---

## 3. Sales Performance by Product

| Product | Orders | Units Sold | Total Revenue (Rs.) | Revenue Share | Avg Order Value (Rs.) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Laptop** | 24 | 136 | 3,889,210 | 31.45% | 162,050.42 |
| **Tablet** | 26 | 127 | 2,884,340 | 23.33% | 110,936.15 |
| **Phone** | 20 | 101 | 2,859,394 | 23.12% | 142,969.70 |
| **Headphones** | 15 | 48 | 1,384,033 | 11.19% | 92,268.87 |
| **Monitor** | 15 | 66 | 1,348,071 | 10.90% | 89,871.40 |
| **Total** | **100** | **478** | **12,365,048** | **100.00%** | **123,650.48** |

**Product Highlights:**
- **Laptop** is the clear revenue leader (`31.45%` of total revenue) and also moves the most units (`136`) with the highest average order value (`Rs. 162,050.42`).
- **Tablet** recorded the highest order frequency (`26` orders), while **Phone** generated nearly the same revenue as Tablet (`Rs. 2.86M` vs `Rs. 2.88M`) in 6 fewer orders due to higher average order value (`Rs. 142,969.70`).
- **Headphones** and **Monitor** together contribute `22.09%` of total revenue and represent opportunities for cross-selling/bundling with Laptops and Phones.

![Viz A: Product Performance by Total Revenue](viz_a_product_performance.png)

---

## 4. Sales Performance by Region

| Region | Orders | Units Sold | Total Revenue (Rs.) | Revenue Share | Avg Order Value (Rs.) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **North** | 28 | 147 | 3,983,635 | 32.22% | 142,272.68 |
| **South** | 27 | 143 | 3,737,852 | 30.23% | 138,438.96 |
| **East** | 19 | 94 | 2,519,639 | 20.38% | 132,612.58 |
| **West** | 26 | 94 | 2,123,922 | 17.18% | 81,689.31 |

**Regional Highlights:**
- **North** and **South** dominate overall performance, accounting for **62.45%** of total revenue combined.
- **West** had nearly as many orders (`26`) as South (`27`), yet generated `43%` less revenue than South because its average order value (`Rs. 81,689.31`) and units per order (`3.62`) were significantly lower.
- **East** achieved a strong average order value (`Rs. 132,612.58`) despite having the fewest orders (`19`), suggesting strong demand per buyer with room to grow order volume.

![Viz B: Regional Revenue Comparison](viz_b_regional_revenue.png)

---

## 5. Monthly Sales Trend

| Month | Orders | Units Sold | Total Revenue (Rs.) | Revenue Share | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **2024-01** | 31 | 147 | 4,120,524 | 33.32% | Full month (31 days) |
| **2024-02** | 29 | 112 | 2,656,050 | 21.48% | Full leap-year month (29 days) |
| **2024-03** | 31 | 175 | 4,485,006 | 36.27% | Peak month (31 days) |
| **2024-04** | 9 | 44 | 1,103,468 | 8.92% | Partial month (`Apr 1–Apr 9`) |

**Monthly Highlights:**
- **March 2024** was the strongest month both in revenue (`Rs. 4,485,006`) and volume (`175` units), rebounding sharply (`+68.9%`) after a slower February (`Rs. 2,656,050`).
- **April 2024** includes only the first 9 days of the month, averaging `Rs. 122,608/day` — slightly below January (`Rs. 132,920/day`) and March (`Rs. 144,678/day`), but well ahead of February (`Rs. 91,588/day`).

---

## 6. Key Insights & Recommendations

1. **Prioritize Laptop & Phone Inventory in North and South:** The top three products (Laptop, Tablet, Phone) generate **77.90%** of all revenue, and North + South represent over **62%** of total sales. Maintaining stock availability for high-ticket Laptops and Phones in these regions protects core revenue.
2. **Lift Average Order Value in the West Region:** West already has healthy transaction count (`26` orders) but the lowest basket size (`Rs. 81,689`). Introducing multi-unit discounts or accessory bundles (e.g., Laptop + Monitor / Phone + Headphones) could significantly increase West revenue without needing more customers.
3. **Grow Order Volume in the East Region:** East buyers already spend heavily per order (`Rs. 132,613` AOV), so targeted marketing campaigns to acquire more transactions in East can yield high ROI.
4. **Investigate the February Dip:** February experienced a sharp drop in units sold (`112` vs `147` in January and `175` in March). Reviewing pricing, promotions, or seasonal demand in February can help smooth Q1 revenue volatility.

---

## 7. Project Structure & How to Run

### Repository Structure
```text
.
├── README.md                     # Project overview, setup, and documentation
├── sales_analysis.py             # Main pandas analysis script
├── sales_data.csv                # Raw sales dataset (100 transactions)
├── analysis_report.md            # Formatted analysis report & insights
├── requirements.txt              # Python package dependencies (pandas, matplotlib)
├── Sales Data Analysis.ipynb     # Interactive walkthrough & charting notebook
├── viz_a_product_performance.png # Viz A: Product performance horizontal bar chart
└── viz_b_regional_revenue.png    # Viz B: Regional revenue comparison column chart
```

### Setup & Execution
```bash
pip install -r requirements.txt
python sales_analysis.py
```
