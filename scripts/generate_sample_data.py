"""
Generate sample CSV data files for Power BI development/testing
Usage: python scripts/generate_sample_data.py
"""
import pandas as pd
import numpy as np
from datetime import datetime
import os

np.random.seed(42)
OUT = "datasets/sample_data"
os.makedirs(OUT, exist_ok=True)

# Date dimension
dates = pd.date_range("2022-01-01", "2024-12-31", freq="D")
date_df = pd.DataFrame({
    "Date":      dates,
    "Year":      dates.year,
    "Quarter":   dates.to_series().dt.to_period("Q").astype(str),
    "Month":     dates.month,
    "MonthName": dates.strftime("%B"),
    "Week":      dates.isocalendar().week,
    "DayOfWeek": dates.day_name(),
    "IsWeekend": dates.dayofweek >= 5,
})
date_df.to_csv(f"{OUT}/dates.csv", index=False)
print(f"dates.csv ({len(date_df)} rows)")

# Products
categories = {
    "Electronics": ["Phones","Laptops","Tablets","Accessories"],
    "Clothing":    ["Shirts","Pants","Shoes","Jackets"],
    "Food":        ["Beverages","Snacks","Dairy","Produce"]
}
products = []
pid = 1
for cat, subs in categories.items():
    for sub in subs:
        for i in range(1, 6):
            products.append({"ProductID": pid, "ProductName": f"{sub} Model {i}",
                              "Category": cat, "SubCategory": sub,
                              "Cost": round(np.random.uniform(5, 500), 2)})
            pid += 1
prod_df = pd.DataFrame(products)
prod_df.to_csv(f"{OUT}/products.csv", index=False)
print(f"products.csv ({len(prod_df)} rows)")

# Customers
cust_df = pd.DataFrame({
    "CustomerID":   range(1, 1001),
    "CustomerName": [f"Customer {i}" for i in range(1, 1001)],
    "Segment":      np.random.choice(["Consumer","Corporate","Home Office"], 1000),
    "Country":      np.random.choice(["USA","Canada","UK","Germany","Australia"], 1000),
    "City":         [f"City {np.random.randint(1,50)}" for _ in range(1000)],
})
cust_df.to_csv(f"{OUT}/customers.csv", index=False)
print(f"customers.csv ({len(cust_df)} rows)")

# Sales (50,000 transactions)
n = 50_000
sale_dates = np.random.choice(dates, n)
quantities  = np.random.randint(1, 20, n)
unit_prices = np.random.uniform(10, 1000, n).round(2)
sales_df = pd.DataFrame({
    "SaleID":      range(1, n + 1),
    "Date":        sale_dates,
    "ProductID":   np.random.randint(1, pid, n),
    "CustomerID":  np.random.randint(1, 1001, n),
    "Region":      np.random.choice(["North","South","East","West","Central"], n),
    "Quantity":    quantities,
    "UnitPrice":   unit_prices,
    "TotalAmount": (quantities * unit_prices).round(2),
})
sales_df.to_csv(f"{OUT}/sales.csv", index=False)
print(f"sales.csv ({len(sales_df)} rows)")
print("\nSample data generated in datasets/sample_data/")
