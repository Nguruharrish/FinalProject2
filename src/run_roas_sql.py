import sqlite3
import pandas as pd

# Load reduced (30%) CSVs
marketing = pd.read_csv("data/processed/blinkit_marketing_performance.csv")
orders = pd.read_csv("data/processed/blinkit_orders.csv")

# Create local SQLite DB
conn = sqlite3.connect("data/processed/blinkit.db")

# Load data into DB tables
marketing.to_sql("blinkit_marketing_performance", conn, if_exists="replace", index=False)
orders.to_sql("blinkit_orders", conn, if_exists="replace", index=False)

# Read SQL file
with open("sql/roas_analysis.sql", "r") as f:
    query = f.read()

# Execute SQL
result = pd.read_sql_query(query, conn)

# Save output
result.to_csv("data/processed/master_roas.csv", index=False)

print("SUCCESS: ROAS generated -> data/processed/master_roas.csv")
