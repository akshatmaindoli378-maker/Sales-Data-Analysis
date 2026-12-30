"""
Sales Data Analysis (Week 3 Assignment)
Loads sales_data.csv with pandas, explores and cleans the data, computes key
sales metrics, and prints a formatted summary report.
"""

from pathlib import Path
import pandas as pd


def load_data(csv_path):
    """Day 1: Load the sales CSV file into a pandas DataFrame."""
    return pd.read_csv(csv_path)


def explore_data(df):
    """Day 2: Display basic dataset structure, columns, and data types."""
    print('=' * 65)
    print('STEP 1: DATA EXPLORATION')
    print('=' * 65)
    print(f'Dataset Shape (rows, columns) : {df.shape}')
    print(f'Columns                       : {", ".join(df.columns)}')
    print('\nColumn Data Types:')
    for col, dtype in df.dtypes.items():
        print(f'  - {col:<12}: {dtype}')


def verify_and_recover_dtypes(df):
    """
    Day 3 (Stage A): Verify column data types and recover values stored as text
    (such as formatted numbers like 'Rs. 37,300' or mixed date strings) BEFORE
    any missing-value filtering drops rows.
    """
    numeric_cols = ['Quantity', 'Price', 'Total_Sales']
    text_cols = ['Product', 'Region', 'Customer_ID']

    print('\n' + '=' * 65)
    print('STEP 2A: DATA TYPE VERIFICATION & RECOVERY')
    print('=' * 65)

    for col in numeric_cols:
        if not pd.api.types.is_numeric_dtype(df[col]):
            # Strip currency symbols, commas, and whitespace before converting to numeric
            cleaned_text = (
                df[col]
                .astype('string')
                .str.replace(r'(?i)rs\.?|[₹$,\s]', '', regex=True)
            )
            recovered = pd.to_numeric(cleaned_text, errors='coerce')
            recovered_count = int(recovered.notna().sum())
            unparseable_count = int(df[col].notna().sum() - recovered_count)
            df[col] = recovered
            print(f'  [RECOVERED] {col:<12}: text -> numeric ({recovered_count} valid, {unparseable_count} unparseable)')
        else:
            print(f'  [OK]        {col:<12}: already numeric ({df[col].dtype})')

    if not pd.api.types.is_datetime64_any_dtype(df['Date']):
        date_text = df['Date'].astype('string').str.strip()
        parsed_dates = pd.to_datetime(date_text, format='mixed', errors='coerce')
        recovered_dates = int(parsed_dates.notna().sum())
        invalid_dates = int(df['Date'].notna().sum() - recovered_dates)
        df['Date'] = parsed_dates
        print(f'  [RECOVERED] {"Date":<12}: text -> datetime ({recovered_dates} valid, {invalid_dates} invalid)')
    else:
        print(f'  [OK]        {"Date":<12}: already datetime ({df["Date"].dtype})')

    # Trim accidental surrounding whitespace on text columns without altering NaNs
    for col in text_cols:
        mask = df[col].notna()
        df.loc[mask, col] = df.loc[mask, col].astype(str).str.strip()

    return df


def clean_data(raw_df, output_dir=None):
    """
    Day 3 (Stage B & C): Verify/recover data types, perform exact 2-of-3 math
    recovery on (Quantity, Price, Total_Sales), quarantine unrecoverable rows
    for data-source investigation, fill non-critical text gaps, and deduplicate.
    """
    df = verify_and_recover_dtypes(raw_df.copy())

    missing_before = int(df.isna().sum().sum())
    duplicates_before = int(df.duplicated().sum())

    # Exact algebraic recovery using Total_Sales = Quantity * Price
    # Avoids distorting skewed/multi-product data with median guesses
    missing_sales = df['Total_Sales'].isna() & df['Quantity'].notna() & df['Price'].notna()
    df.loc[missing_sales, 'Total_Sales'] = (
        df.loc[missing_sales, 'Quantity'] * df.loc[missing_sales, 'Price']
    )

    missing_price = df['Price'].isna() & df['Total_Sales'].notna() & (df['Quantity'] > 0)
    df.loc[missing_price, 'Price'] = (
        df.loc[missing_price, 'Total_Sales'] / df.loc[missing_price, 'Quantity']
    )

    missing_qty = df['Quantity'].isna() & df['Total_Sales'].notna() & (df['Price'] > 0)
    df.loc[missing_qty, 'Quantity'] = (
        df.loc[missing_qty, 'Total_Sales'] / df.loc[missing_qty, 'Price']
    )

    math_recovered = int(missing_sales.sum() + missing_price.sum() + missing_qty.sum())

    # Quarantine rows still missing Date or 2+ numeric fields for source investigation
    critical_cols = ['Date', 'Quantity', 'Price', 'Total_Sales']
    unrecoverable_mask = df[critical_cols].isna().any(axis=1)
    quarantined_df = df.loc[unrecoverable_mask].copy()
    df = df.loc[~unrecoverable_mask].copy()

    if not quarantined_df.empty and output_dir is not None:
        quarantine_path = Path(output_dir) / 'quarantined_rows.csv'
        quarantined_df.to_csv(quarantine_path, index=False)

    # Fill non-critical missing text labels with 'Unknown' so valid sales are preserved
    for col in ['Product', 'Region', 'Customer_ID']:
        if df[col].isna().any():
            df[col] = df[col].fillna('Unknown')

    # Remove exact duplicate records
    df = df.drop_duplicates()

    # Verify Quantity * Price matches Total_Sales across all clean rows
    mismatches = int(((df['Quantity'] * df['Price'] - df['Total_Sales']).abs() > 1e-6).sum())

    print('\n' + '=' * 65)
    print('STEP 2B: DATA CLEANING & QUARANTINE SUMMARY')
    print('=' * 65)
    print(f'Missing Values Found (after type fix) : {missing_before}')
    print(f'Values Recovered via Exact Math       : {math_recovered}')
    print(f'Rows Quarantined for Investigation    : {len(quarantined_df)}')
    print(f'Duplicate Rows Found (before)         : {duplicates_before}')
    print(f'Cleaned Dataset Shape                 : {df.shape}')
    print(f'Missing Values Remaining              : {int(df.isna().sum().sum())}')
    print(f'Calculation Mismatches                : {mismatches}')

    return df, quarantined_df


def analyze_sales(df):
    """Day 4: Calculate key sales metrics and grouped breakdowns."""
    total_revenue = df['Total_Sales'].sum()
    avg_order_value = df['Total_Sales'].mean()
    median_order_value = df['Total_Sales'].median()
    total_units = int(df['Quantity'].sum())
    avg_units_per_order = df['Quantity'].mean()

    highest_row = df.loc[df['Total_Sales'].idxmax()]
    lowest_row = df.loc[df['Total_Sales'].idxmin()]

    # Revenue and unit breakdown by Product
    product_summary = (
        df.groupby('Product')
        .agg(
            Orders=('Total_Sales', 'count'),
            Units_Sold=('Quantity', 'sum'),
            Total_Revenue=('Total_Sales', 'sum'),
            Avg_Order_Value=('Total_Sales', 'mean'),
        )
        .sort_values(by='Total_Revenue', ascending=False)
    )
    product_summary['Share_%'] = (product_summary['Total_Revenue'] / total_revenue) * 100

    # Revenue and unit breakdown by Region
    region_summary = (
        df.groupby('Region')
        .agg(
            Orders=('Total_Sales', 'count'),
            Units_Sold=('Quantity', 'sum'),
            Total_Revenue=('Total_Sales', 'sum'),
            Avg_Order_Value=('Total_Sales', 'mean'),
        )
        .sort_values(by='Total_Revenue', ascending=False)
    )
    region_summary['Share_%'] = (region_summary['Total_Revenue'] / total_revenue) * 100

    # Monthly sales trend
    df_monthly = df.copy()
    df_monthly['Month'] = df_monthly['Date'].dt.to_period('M').astype(str)
    monthly_summary = (
        df_monthly.groupby('Month')
        .agg(
            Orders=('Total_Sales', 'count'),
            Units_Sold=('Quantity', 'sum'),
            Total_Revenue=('Total_Sales', 'sum'),
        )
        .sort_index()
    )
    monthly_summary['Share_%'] = (monthly_summary['Total_Revenue'] / total_revenue) * 100

    return {
        'date_start': df['Date'].min().strftime('%Y-%m-%d'),
        'date_end': df['Date'].max().strftime('%Y-%m-%d'),
        'total_orders': len(df),
        'total_revenue': total_revenue,
        'avg_order_value': avg_order_value,
        'median_order_value': median_order_value,
        'total_units': total_units,
        'avg_units_per_order': avg_units_per_order,
        'highest_row': highest_row,
        'lowest_row': lowest_row,
        'product_summary': product_summary,
        'region_summary': region_summary,
        'monthly_summary': monthly_summary,
    }


def print_report(results):
    """Day 5: Print a clean, formatted sales analysis report with key insights."""
    product_df = results['product_summary']
    region_df = results['region_summary']
    monthly_df = results['monthly_summary']

    best_product = product_df.index[0]
    best_region = region_df.index[0]
    best_month = monthly_df['Total_Revenue'].idxmax()
    highest = results['highest_row']
    lowest = results['lowest_row']

    print('\n' + '=' * 65)
    print('                 SALES DATA ANALYSIS REPORT')
    print('=' * 65)
    print(f"Date Range           : {results['date_start']} to {results['date_end']}")
    print(f"Total Transactions   : {results['total_orders']}")
    print(f"Total Revenue        : Rs. {results['total_revenue']:,.2f}")
    print(f"Average Order Value  : Rs. {results['avg_order_value']:,.2f}")
    print(f"Median Order Value   : Rs. {results['median_order_value']:,.2f}")
    print(f"Total Units Sold     : {results['total_units']:,} (Avg {results['avg_units_per_order']:.2f} units/order)")
    print(
        f"Highest Single Sale  : Rs. {highest['Total_Sales']:,.2f} "
        f"({highest['Product']}, {highest['Customer_ID']}, {highest['Region']}, "
        f"{highest['Date'].strftime('%Y-%m-%d')})"
    )
    print(
        f"Lowest Single Sale   : Rs. {lowest['Total_Sales']:,.2f} "
        f"({lowest['Product']}, {lowest['Customer_ID']}, {lowest['Region']}, "
        f"{lowest['Date'].strftime('%Y-%m-%d')})"
    )

    print('\n--- Sales Performance by Product ---')
    print(f"{'Product':<12} {'Orders':>6} {'Units':>6} {'Total Revenue':>16} {'Share':>8} {'Avg Order':>14}")
    print('-' * 65)
    for product, row in product_df.iterrows():
        print(
            f"{product:<12} {int(row['Orders']):>6} {int(row['Units_Sold']):>6} "
            f"Rs. {row['Total_Revenue']:>11,.0f} {row['Share_%']:>7.2f}% "
            f"Rs. {row['Avg_Order_Value']:>10,.2f}"
        )

    print('\n--- Sales Performance by Region ---')
    print(f"{'Region':<12} {'Orders':>6} {'Units':>6} {'Total Revenue':>16} {'Share':>8} {'Avg Order':>14}")
    print('-' * 65)
    for region, row in region_df.iterrows():
        print(
            f"{region:<12} {int(row['Orders']):>6} {int(row['Units_Sold']):>6} "
            f"Rs. {row['Total_Revenue']:>11,.0f} {row['Share_%']:>7.2f}% "
            f"Rs. {row['Avg_Order_Value']:>10,.2f}"
        )

    print('\n--- Monthly Sales Trend ---')
    print(f"{'Month':<12} {'Orders':>6} {'Units':>6} {'Total Revenue':>16} {'Share':>8}")
    print('-' * 52)
    for month, row in monthly_df.iterrows():
        print(
            f"{month:<12} {int(row['Orders']):>6} {int(row['Units_Sold']):>6} "
            f"Rs. {row['Total_Revenue']:>11,.0f} {row['Share_%']:>7.2f}%"
        )

    print('\n--- Key Insights ---')
    print(
        f"1. Best-Selling Product: {best_product} generated Rs. "
        f"{product_df.loc[best_product, 'Total_Revenue']:,.0f} "
        f"({product_df.loc[best_product, 'Share_%']:.2f}% of total revenue) across "
        f"{int(product_df.loc[best_product, 'Units_Sold'])} units."
    )
    print(
        f"2. Top-Performing Region: {best_region} led with Rs. "
        f"{region_df.loc[best_region, 'Total_Revenue']:,.0f} "
        f"({region_df.loc[best_region, 'Share_%']:.2f}% of total revenue)."
    )
    print(
        f"3. Strongest Month: {best_month} achieved the highest monthly revenue at "
        f"Rs. {monthly_df.loc[best_month, 'Total_Revenue']:,.0f} "
        f"({int(monthly_df.loc[best_month, 'Units_Sold'])} units sold)."
    )
    print('=' * 65)


def main():
    # Resolve sales_data.csv relative to this script so it runs from any directory
    base_dir = Path(__file__).resolve().parent
    csv_path = base_dir / 'sales_data.csv'

    raw_df = load_data(csv_path)
    explore_data(raw_df)
    clean_df, _quarantined_df = clean_data(raw_df, output_dir=base_dir)
    results = analyze_sales(clean_df)
    print_report(results)

    input('\nPress Enter to exit...')


if __name__ == '__main__':
    main()
