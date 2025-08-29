# Sales Performance Dashboard & Analytics

**Tech:** SQL, Python (Pandas, Scikit-learn), Power BI, Excel  
**Year:** 2025

This repo demonstrates an end-to-end analytics workflow:
- Generate & clean sales data (50k+ rows)
- Aggregate KPIs by region, category, and product
- Seasonal analysis & forecasting of monthly revenue
- Power BI-ready dataset and DAX measures for dashboarding

## Quickstart

```bash
# 1) Create venv (optional)
python -m venv .venv && source .venv/bin/activate  # (Windows: .venv\Scripts\activate)

# 2) Install dependencies
pip install -r requirements.txt

# 3) Generate synthetic raw data (50,000+ rows)
python src/generate_data.py

# 4) Clean & aggregate for analytics + export Power BI CSV
python src/data_cleaning.py

# 5) Build features & evaluate forecasting (prints metrics)
python src/forecasting.py
```

Artifacts created:
- `data/sales_raw.csv` — synthetic raw transactions (50k+ rows)
- `data/sales_cleaned.csv` — enriched dataset (ready for Power BI)
- `data/monthly_sales.csv` — monthly aggregated revenue
- `reports/forecast_report.json` — train/test metrics + next-quarter forecasts
- `reports/feature_info.json` — feature engineering details

### Power BI
Use `data/sales_cleaned.csv` and `data/monthly_sales.csv` as sources.
See `powerbi/README_powerbi.md` and `powerbi/dax_measures.txt` for visuals & measures.

## Project Structure
```
sales-performance-dashboard/
├─ data/
│  ├─ sales_raw.csv
│  ├─ sales_cleaned.csv
│  └─ monthly_sales.csv
├─ src/
│  ├─ generate_data.py
│  ├─ data_cleaning.py
│  ├─ feature_engineering.py
│  ├─ forecasting.py
│  └─ sql_queries.sql
├─ powerbi/
│  ├─ README_powerbi.md
│  └─ dax_measures.txt
├─ reports/
│  ├─ forecast_report.json
│  └─ feature_info.json
├─ requirements.txt
└─ README.md
```

## Notes
- The synthetic generator creates realistic seasonality, product/category mixes, and regional effects.
- The forecasting script uses linear regression with trend + Fourier terms for seasonality.
- Replace/append with real data if available.
