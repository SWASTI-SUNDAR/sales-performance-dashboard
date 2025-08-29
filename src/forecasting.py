import json
import pandas as pd
import numpy as np

import os
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score, mean_absolute_error
from sklearn.impute import SimpleImputer

MONTHLY_PATH = os.path.join(DATA_DIR, "monthly_sales.csv")
REPORT_PATH = os.path.join(REPORTS_DIR, "forecast_report.json")

def train_forecast():
    monthly = pd.read_csv(MONTHLY_PATH)
    monthly["t"] = np.arange(len(monthly))

    # Fourier seasonality + simple lags
    monthly["sin1"] = np.sin(2 * np.pi * monthly["t"] / 12)
    monthly["cos1"] = np.cos(2 * np.pi * monthly["t"] / 12)
    monthly["sin2"] = np.sin(4 * np.pi * monthly["t"] / 12)
    monthly["cos2"] = np.cos(4 * np.pi * monthly["t"] / 12)

    monthly["lag1"] = monthly["MonthlySales"].shift(1)
    monthly["lag3"] = monthly["MonthlySales"].shift(3)
    monthly["ma3"] = monthly["MonthlySales"].rolling(3).mean()

    # Drop initial NaNs from lags
    monthly_model = monthly.dropna().reset_index(drop=True)

    features = ["t", "sin1", "cos1", "sin2", "cos2", "lag1", "lag3", "ma3"]
    target = "MonthlySales"

    # Train/test split (last 6 months as test)
    train = monthly_model.iloc[:-6]
    test = monthly_model.iloc[-6:]

    X_train, y_train = train[features], train[target]
    X_test, y_test = test[features], test[target]

    # Model
    model = Ridge(alpha=1.0, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)

    # Roll-forward next 3 months forecast
    future_rows = []
    last_idx = monthly["t"].iloc[-1]
    df_ext = monthly.copy()

    # For iterative forecasting, we need to append predicted values to compute lags
    for h in range(1, 4):
        t = last_idx + h
        sin1 = np.sin(2 * np.pi * t / 12)
        cos1 = np.cos(2 * np.pi * t / 12)
        sin2 = np.sin(4 * np.pi * t / 12)
        cos2 = np.cos(4 * np.pi * t / 12)

        # Compute lags from df_ext
        lag1 = df_ext["MonthlySales"].iloc[-1]
        lag3 = df_ext["MonthlySales"].iloc[-3] if len(df_ext) >= 3 else lag1
        ma3 = df_ext["MonthlySales"].iloc[-3:].mean()

        row = pd.DataFrame([{
            "t": t, "sin1": sin1, "cos1": cos1, "sin2": sin2, "cos2": cos2,
            "lag1": lag1, "lag3": lag3, "ma3": ma3
        }])

        yhat = model.predict(row)[0]
        df_ext = pd.concat([df_ext, pd.DataFrame({"MonthlySales": [yhat]})], ignore_index=True)
        future_rows.append(float(yhat))

    report = {
        "r2_test": r2,
        "mae_test": mae,
        "next_3_months_forecast": future_rows
    }

    with open(REPORT_PATH, "w") as f:
        json.dump(report, f, indent=2)

    print("R^2 (test):", round(r2, 4))
    print("MAE (test):", round(mae, 2))
    print("Next 3 months forecast:", [round(x, 2) for x in future_rows])

if __name__ == "__main__":
    train_forecast()
