# Sales Data Analysis – Python & pandas (Week 3 Assignment)

## Project Overview & Objectives

**Sales Data Analysis** is a Python data analysis project built with **pandas** to load, explore, clean, and analyze 100 daily sales transactions from `sales_data.csv` (`2024-01-01` to `2024-04-09`). The program computes key revenue, product, regional, and monthly metrics and outputs a structured report with actionable business insights.

### Objectives
- Load and inspect structured tabular data (`sales_data.csv`) using `pandas`.
- Explore dataset dimensions, column names, data types, and summary statistics.
- Clean data defensively by parsing dates, handling missing values appropriately, removing duplicates, and verifying `Quantity * Price == Total_Sales`.
- Calculate multiple core business metrics (total revenue, average & median order value, total units sold, highest/lowest transactions, best-selling product, top region, and monthly trends).
- Produce a clean, readable console report (`sales_analysis.py`) alongside a detailed Markdown report (`analysis_report.md`) and an interactive walkthrough notebook (`Sales Data Analysis.ipynb`).

---

## Setup & Installation Instructions

### Prerequisites
- **Python 3.8 or higher**
- **pip** (Python package installer)

### Installation Steps
1. **Clone or download the repository:**
   ```bash
   git clone https://github.com/akshatmaindoli378-maker/Sales-Data-Analysis.git
   cd Sales-Data-Analysis
   ```
   *(Update the repository URL above if you choose a different repository name.)*

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

### How to Run
- **Run the standalone script in Command Prompt / PowerShell / Terminal:**
  ```bash
  python sales_analysis.py
  ```
- **Run the interactive walkthrough notebook:**
  Open `Sales Data Analysis.ipynb` in Jupyter Notebook or JupyterLab and run all cells from top to bottom.

---

## Code Structure Explanation

### Repository Layout
```text
.
├── README.md                     # Project overview, setup, and technical documentation
├── sales_analysis.py             # Standalone commented pandas analysis script
├── sales_data.csv                # Raw dataset (100 transactions × 7 columns)
├── analysis_report.md            # Detailed formatted analysis report & business insights
├── requirements.txt              # Python dependency specification (pandas, matplotlib)
├── Sales Data Analysis.ipynb     # Interactive step-by-step notebook with visualisations
├── viz_a_product_performance.png # Viz A: Product performance bar chart
└── viz_b_regional_revenue.png    # Viz B: Regional revenue comparison column chart
```

### Functions in `sales_analysis.py`
1. **`load_data(csv_path)` (Day 1):** Loads `sales_data.csv` into a pandas DataFrame using a path resolved relative to the script (`Path(__file__).resolve().parent`).
2. **`explore_data(df)` (Day 2):** Prints the dataset shape, column names, and column data types.
3. **`verify_and_recover_dtypes(df)` & `clean_data(raw_df)` (Day 3):** Works on a safe copy (`raw_df.copy()`), first verifies and recovers numeric/date values that may have been stored as text before any row is dropped, then recovers any missing value among `(Quantity, Price, Total_Sales)` exactly using `Total_Sales = Quantity * Price`, quarantines truly unrecoverable rows into `quarantined_df` (`quarantined_rows.csv` if non-empty) for source investigation, labels missing non-critical text fields as `'Unknown'`, removes duplicates, and verifies `Quantity * Price == Total_Sales`.
4. **`analyze_sales(df)` (Day 4):** Computes total revenue, average/median order value, total & average units sold, highest/lowest single transactions, and grouped performance tables by **Product**, **Region**, and **Month**.
5. **`print_report(results)` & `main()` (Day 5):** Formats all calculated metrics, aligned breakdown tables, and top 3 business insights cleanly to the terminal, pausing with `Press Enter to exit...` at the end.

---

## Key Results Snapshot

For the complete tables, breakdowns, and recommendations, see **[analysis_report.md](analysis_report.md)**.

| Metric | Result |
| :--- | :--- |
| **Date Range** | `2024-01-01` to `2024-04-09` (100 transactions) |
| **Total Revenue** | `Rs. 12,365,048.00` |
| **Average Order Value** | `Rs. 123,650.48` (Median: `Rs. 97,955.50`) |
| **Total Units Sold** | `478` units |
| **Best-Selling Product** | **Laptop** (`Rs. 3,889,210` — `31.45%` share, `136` units) |
| **Top-Performing Region** | **North** (`Rs. 3,983,635` — `32.22%` share) |
| **Strongest Month** | **March 2024** (`Rs. 4,485,006` — `36.27%` share) |

---

## Visualisations

### Viz A — Product Performance (Bar Chart)
![Viz A: Product Performance by Total Revenue](viz_a_product_performance.png)

### Viz B — Regional Revenue Comparison (Column Chart)
![Viz B: Regional Revenue Comparison](viz_b_regional_revenue.png)

---

## How the Technical Requirements Were Met

| Requirement | Implementation |
| :--- | :--- |
| **Use pandas to load and analyze data** | Used `pd.read_csv()`, `pd.to_datetime()`, `.groupby().agg()`, `.sort_values()`, and `.idxmax()` / `.idxmin()` in both `sales_analysis.py` and `Sales Data Analysis.ipynb`. |
| **Handle missing values appropriately** | Implemented pre-filter data type verification/recovery (`verify_and_recover_dtypes()`), exact 2-of-3 algebraic recovery on `(Quantity, Price, Total_Sales)`, quarantine isolation of unrecoverable rows (`quarantined_df`), `'Unknown'` labels for non-critical text gaps, and duplicate removal via `.drop_duplicates()`. |
| **Calculate at least 3 different metrics** | Computed 8+ metrics: total revenue, average order value, median order value, total units sold, highest/lowest transactions, product revenue/share, regional revenue/share, and monthly revenue trend. |
| **Create a clean, formatted report** | Formatted console report generated by `print_report()` plus a full Markdown report in [analysis_report.md](analysis_report.md). |
| **Add comments explaining each step** | Documented every step (Days 1–5) with clear docstrings and inline comments in `sales_analysis.py` and `# REMARK:` notes in `Sales Data Analysis.ipynb`. |
