import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
import joblib
import os

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("data/processed/blinkit_orders.csv")

# =========================
# FEATURE ENGINEERING
# =========================

# Convert to datetime
df["order_date"] = pd.to_datetime(df["order_date"])
df["promised_delivery_time"] = pd.to_datetime(df["promised_delivery_time"])
df["actual_delivery_time"] = pd.to_datetime(df["actual_delivery_time"])

# Target variable
df["is_late"] = (df["actual_delivery_time"] > df["promised_delivery_time"]).astype(int)

# Time features
df["hour"] = df["order_date"].dt.hour
df["day_of_week"] = df["order_date"].dt.dayofweek  # 0=Monday

# Select features
features = [
    "hour",
    "day_of_week",
    "store_id",
    "delivery_partner_id"
]

X = df[features]
y = df["is_late"]

# =========================
# ENCODING
# =========================
encoders = {}

for col in ["store_id", "delivery_partner_id"]:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col].astype(str))
    encoders[col] = le

# =========================
# TRAIN TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# =========================
# MODEL
# =========================
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    random_state=42
)

model.fit(X_train, y_train)

# =========================
# EVALUATION
# =========================
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:,1]

print(classification_report(y_test, y_pred))
print("AUC:", roc_auc_score(y_test, y_prob))

# =========================
# SAVE MODEL
# =========================
os.makedirs("src", exist_ok=True)

joblib.dump({
    "model": model,
    "encoders": encoders
}, "src/model.pkl")

print("MODEL SAVED → src/model.pkl")
