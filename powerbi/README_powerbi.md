# Power BI Setup

1. **Get Data** → CSV → select both:
   - `data/sales_cleaned.csv`
   - `data/monthly_sales.csv`

2. Build visuals:
   - Line chart: `monthly_sales.YearMonth` vs `MonthlySales`
   - Line chart: `monthly_sales.YearMonth` vs `MonthlyProfit`
   - Bar chart: Top Regions by `NetSales`
   - Bar chart: Top Categories by `NetSales`
   - KPI Cards: Total Sales (`SUM(NetSales)`), Total Profit (`SUM(Profit)`), Orders, Customers
   - Table: Product-level `NetSales`, `Profit`, `Quantity`

3. Create measures from `powerbi/dax_measures.txt`.

4. (Optional) Add a date table for better time intelligence.
