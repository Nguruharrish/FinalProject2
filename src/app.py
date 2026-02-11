import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# =========================
# CONFIG
# =========================
st.set_page_config(page_title="Blinkit AI Platform", layout="wide")

# =========================
# LOAD DATA
# =========================
roas_df = pd.read_csv("data/processed/master_roas.csv")
model_bundle = joblib.load("src/model.pkl")
model = model_bundle["model"]
encoders = model_bundle["encoders"]

# =========================
# SIDEBAR
# =========================
st.sidebar.title("Blinkit AI Platform")
page = st.sidebar.radio("Navigation", ["ROAS Dashboard", "Delay Risk Predictor"])

# =========================
# PAGE 1 — ROAS DASHBOARD
# =========================
if page == "ROAS Dashboard":
    st.title("Marketing ROAS Dashboard")

    roas_df["date"] = pd.to_datetime(roas_df["date"])

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", f"₹ {int(roas_df['revenue'].sum()):,}")
    col2.metric("Total Spend", f"₹ {int(roas_df['spend'].sum()):,}")
    avg_roas = roas_df["roas"].mean()
    col3.metric("Avg ROAS", f"{round(avg_roas,2)}x")

    # Date filter
    min_date = roas_df["date"].min()
    max_date = roas_df["date"].max()
    date_range = st.date_input("Select Date Range", [min_date, max_date])

    if len(date_range) == 2:
        filtered = roas_df[
            (roas_df["date"] >= pd.to_datetime(date_range[0])) &
            (roas_df["date"] <= pd.to_datetime(date_range[1]))
        ]
    else:
        filtered = roas_df

    # Chart
    fig = px.bar(
        filtered,
        x="date",
        y="spend",
        title="Daily Spend vs Revenue",
        labels={"spend": "Ad Spend"}
    )

    fig2 = px.line(
        filtered,
        x="date",
        y="revenue",
        title="Revenue Trend"
    )

    st.plotly_chart(fig, use_container_width=True)
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("ROAS Table")
    st.dataframe(filtered)

# =========================
# PAGE 2 — DELAY PREDICTOR
# =========================
if page == "Delay Risk Predictor":
    st.title("Delivery Delay Risk Predictor")

    hour = st.slider("Hour of Day", 0, 23, 18)
    day = st.selectbox("Day of Week", 
        ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
    store_id = st.text_input("Store ID")
    partner_id = st.text_input("Delivery Partner ID")

    day_map = {
        "Monday":0,"Tuesday":1,"Wednesday":2,
        "Thursday":3,"Friday":4,"Saturday":5,"Sunday":6
    }

    if st.button("Predict Delay Risk"):
        try:
            day_num = day_map[day]

            store_enc = encoders["store_id"].transform([store_id])[0]
            partner_enc = encoders["delivery_partner_id"].transform([partner_id])[0]

            X_input = [[hour, day_num, store_enc, partner_enc]]
            prob = model.predict_proba(X_input)[0][1]

            if prob > 0.7:
                st.error(f"⚠️ High Risk of Delay ({round(prob*100,2)}%)")
            elif prob > 0.4:
                st.warning(f"⚠️ Medium Risk of Delay ({round(prob*100,2)}%)")
            else:
                st.success(f"✅ Low Risk ({round(prob*100,2)}%)")

        except Exception as e:
            st.error("Invalid Store ID or Delivery Partner ID")

