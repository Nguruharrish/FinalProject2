import pandas as pd
import os

INPUT_PATH = "data/raw/"
OUTPUT_PATH = "data/processed/"

os.makedirs(OUTPUT_PATH, exist_ok=True)

files = [
    "blinkit_customer_feedback.csv",
    "blinkit_customers.csv",
    "blinkit_marketing_performance.csv",
    "blinkit_order_items.csv",
    "blinkit_orders.csv",
    "blinkit_products.csv"
]

for file in files:
    df = pd.read_csv(INPUT_PATH + file)
    df_30 = df.sample(frac=0.3, random_state=42)
    df_30.to_csv(OUTPUT_PATH + file, index=False)
    print(f"{file} reduced to 30%")
