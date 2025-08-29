import json
import pandas as pd
import numpy as np

import os
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)


MONTHLY_PATH = os.path.join(DATA_DIR, "monthly_sales.csv")
FEATURE_INFO = os.path.join(REPORTS_DIR, "feature_info.json")

def add_features(df):
    # Create time index
    df = df.copy()
    df["t"] = np.arange(len(df))

    # Fourier terms for seasonality (annual)
    # k=2 keeps it simple: sin/cos for 1 and 2 cycles per year
    df["sin1"] = np.sin(2 * np.pi * df["t"] / 12)
    df["cos1"] = np.cos(2 * np.pi * df["t"] / 12)
    df["sin2"] = np.sin(4 * np.pi * df["t"] / 12)
    df["cos2"] = np.cos(4 * np.pi * df["t"] / 12)

    # Lag features (previous 1 and 3 months sales)
    df["lag1"] = df["MonthlySales"].shift(1)
    df["lag3"] = df["MonthlySales"].shift(3)

    # Moving average
    df["ma3"] = df["MonthlySales"].rolling(3).mean()

    return df

if __name__ == "__main__":
    monthly = pd.read_csv(MONTHLY_PATH)
    monthly_fe = add_features(monthly)
    # Save feature info for transparency
    info = {
        "features": ["t", "sin1", "cos1", "sin2", "cos2", "lag1", "lag3", "ma3"],
        "target": "MonthlySales",
        "rows": len(monthly_fe)
    }
    with open(FEATURE_INFO, "w") as f:
        json.dump(info, f, indent=2)
    print("Feature engineering summary saved to", FEATURE_INFO)
