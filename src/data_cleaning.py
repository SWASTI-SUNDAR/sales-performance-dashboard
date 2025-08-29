import pandas as pd
import numpy as np

import os
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)


RAW_PATH = os.path.join(DATA_DIR, "sales_raw.csv")
CLEAN_PATH = os.path.join(DATA_DIR, "sales_cleaned.csv")
MONTHLY_PATH = os.path.join(DATA_DIR, "monthly_sales.csv")

def clean():
    df = pd.read_csv(RAW_PATH, parse_dates=["OrderDate"])

    # Basic sanity drops
    df = df.dropna(subset=["Region", "Category", "Product", "Quantity", "UnitPrice", "CostPerUnit"])

    # Remove impossible values
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0) & (df["CostPerUnit"] > 0)]

    # Compute revenue, cost, profit
    df["GrossSales"] = df["Quantity"] * df["UnitPrice"]
    df["NetSales"] = df["GrossSales"] * (1 - df["Discount"].fillna(0.0))
    df["Cost"] = df["Quantity"] * df["CostPerUnit"]
    df["Profit"] = df["NetSales"] - df["Cost"]

    # Enrich with date parts
    df["Year"] = df["OrderDate"].dt.year
    df["Month"] = df["OrderDate"].dt.month
    df["YearMonth"] = df["OrderDate"].dt.to_period("M").astype(str)

    # Monthly aggregation
    monthly = (
        df.groupby(df["OrderDate"].dt.to_period("M"))
          .agg(MonthlySales=("NetSales", "sum"),
               MonthlyProfit=("Profit", "sum"),
               Orders=("OrderID", "count"),
               Customers=("CustomerID", "nunique"))
          .reset_index()
    )
    monthly.rename(columns={"OrderDate": "YearMonth"}, inplace=True)
    monthly["YearMonth"] = monthly["YearMonth"].astype(str)

    # Save
    df.to_csv(CLEAN_PATH, index=False)
    monthly.to_csv(MONTHLY_PATH, index=False)

    print("Saved cleaned to", CLEAN_PATH, "and monthly to", MONTHLY_PATH)
    return df, monthly

if __name__ == "__main__":
    clean()
