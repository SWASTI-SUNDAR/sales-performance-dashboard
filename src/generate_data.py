import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random

import os
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
OUT_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(OUT_DIR, exist_ok=True)


# Reproducibility
rng = np.random.default_rng(42)
random.seed(42)

# Configuration
N_ROWS = 52000  # 50k+
START_DATE = datetime(2022, 1, 1)
END_DATE = datetime(2024, 12, 31)

regions = ["North", "South", "East", "West", "Central"]
categories = {
    "Electronics": ["Laptop", "Smartphone", "Tablet", "Headphones", "Smartwatch"],
    "Furniture": ["Chair", "Table", "Desk", "Bookshelf", "Couch"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Dress", "Shoes"],
    "Home & Kitchen": ["Mixer", "Blender", "Cookware Set", "Vacuum", "Air Fryer"],
    "Sports": ["Football", "Cricket Bat", "Yoga Mat", "Tennis Racket", "Dumbbells"]
}

# Base prices by category (rough)
base_price = {
    "Electronics": 400,
    "Furniture": 200,
    "Clothing": 35,
    "Home & Kitchen": 120,
    "Sports": 80
}

# Region multipliers
region_mult = {
    "North": 1.10,
    "South": 0.95,
    "East": 1.00,
    "West": 1.05,
    "Central": 0.98
}

# Category popularity (weights)
cat_weights = {
    "Electronics": 0.28,
    "Furniture": 0.18,
    "Clothing": 0.22,
    "Home & Kitchen": 0.17,
    "Sports": 0.15
}

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=int(rng.integers(0, delta.days + 1)),
                             hours=int(rng.integers(0, 24)),
                             minutes=int(rng.integers(0, 60)))

def gen_data(n_rows=N_ROWS):
    rows = []
    order_id = 1
    customer_id = 1000

    for _ in range(n_rows):
        # Date
        dt = random_date(START_DATE, END_DATE)
        month = dt.month

        # Region & Category
        region = rng.choice(list(regions), p=[0.22, 0.2, 0.18, 0.2, 0.2])
        category = rng.choice(list(categories.keys()), 
                              p=[cat_weights[c] for c in categories.keys()])
        product = rng.choice(categories[category])

        # Quantity depends on category
        q_base = {"Electronics": 1.2, "Furniture": 1.4, "Clothing": 3.5, "Home & Kitchen": 2.0, "Sports": 2.2}[category]
        quantity = max(1, int(rng.normal(q_base, 0.8)))

        # Unit price with region and seasonal multiplier
        seasonality = 1.0 + 0.15*np.sin(2*np.pi*(month)/12.0) + 0.1*np.cos(2*np.pi*(month)/6.0)
        price_noise = rng.normal(0, 0.08)
        unit_price = max(5, base_price[category] * region_mult[region] * seasonality * (1 + price_noise))

        # Discount occasional
        discount = float(np.clip(rng.normal(0.05, 0.05), 0.0, 0.3))

        # Cost as a share of unit price
        cost_per_unit = unit_price * float(np.clip(rng.normal(0.65, 0.05), 0.5, 0.8))

        # Customer churn-like pattern: some repeat customers
        if rng.random() < 0.08:
            customer_id += 1
        cust_id = customer_id

        rows.append({
            "OrderID": order_id,
            "OrderDate": dt.strftime("%Y-%m-%d %H:%M:%S"),
            "Region": region,
            "Category": category,
            "Product": product,
            "Quantity": quantity,
            "UnitPrice": round(unit_price, 2),
            "Discount": round(discount, 3),
            "CustomerID": cust_id,
            "CostPerUnit": round(cost_per_unit, 2)
        })
        order_id += 1

    df = pd.DataFrame(rows)
    return df

if __name__ == "__main__":
    df = gen_data()
    df.to_csv(os.path.join(OUT_DIR, "sales_raw.csv"), index=False)
    print("Generated:", len(df), "rows -> data/sales_raw.csv")
