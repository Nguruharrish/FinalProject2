import pandas as pd
import os

INPUT_FILE = "data/raw/blinkit_data.xlsx"
OUTPUT_PATH = "data/raw/"

os.makedirs(OUTPUT_PATH, exist_ok=True)

sheets = {
    "blinkit_customer_feedback": "blinkit_customer_feedback.csv",
    "blinkit_customers": "blinkit_customers.csv",
    "blinkit_marketing_performance": "blinkit_marketing_performance.csv",
    "blinkit_order_items": "blinkit_order_items.csv",
    "blinkit_orders": "blinkit_orders.csv",
    "blinkit_products": "blinkit_products.csv"
}

for sheet, filename in sheets.items():
    df = pd.read_excel(INPUT_FILE, sheet_name=sheet)
    df.to_csv(OUTPUT_PATH + filename, index=False)
    print(f"{sheet} → {filename}")
