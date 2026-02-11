🚀 Blinkit AI Business Decision Platform

Author: Guru Harrish
Project Type: Full-Stack Data Science / AI Platform
Domain: Q-Commerce, Marketing Analytics, Operations Intelligence, Business AI

📌 Project Overview

The Blinkit AI Business Decision Platform is a unified data-driven system that integrates:

Marketing Analytics (ROAS)

Operational Intelligence (Delivery Delay Prediction)

Machine Learning

SQL Analytics

Interactive Dashboards

It transforms raw business data into actionable intelligence for marketing teams, operations teams, and management.

🎯 Business Problems Solved
1. Marketing ROI Blindness

Marketing spends heavily on campaigns but lacks clarity on:

Which campaigns generate revenue

Which campaigns waste money

2. Operational Inefficiency

Delivery delays happen, but there is:

No predictive system

No risk forecasting

No proactive planning

3. Data Silos

Data exists across:

Marketing sheets

Order systems

Customer feedback

Logistics data
But no unified intelligence platform exists.

✅ Solutions Implemented
📊 Marketing Intelligence (ROAS)

Daily revenue aggregation

Daily marketing spend aggregation

SQL-based ROAS calculation

Business performance tracking

🤖 Predictive Intelligence (ML)

Delivery delay prediction model

Risk classification (Low / Medium / High)

Real-time prediction system

Operational planning support

📈 Business Dashboard

Interactive analytics

KPI monitoring

Decision-support interface

Management reporting system

🧱 System Architecture
Excel (Multi-sheet)
   ↓
CSV Extraction
   ↓
30% Data Reduction
   ↓
SQL Analytics (ROAS)
   ↓
ML Model Training
   ↓
Model Serialization (model.pkl)
   ↓
Streamlit Dashboard

📂 Project Structure
blinkit-ai-platform/
│
├── data/
│   ├── raw/              # Original extracted CSV files
│   └── processed/        # Cleaned + reduced datasets + outputs
│
├── sql/
│   └── roas_analysis.sql # SQL ROAS calculation logic
│
├── src/
│   ├── extract_excel.py  # Excel → CSV extractor
│   ├── reduce_data.py    # 30% dataset reducer
│   ├── run_roas_sql.py   # SQL execution engine
│   ├── train_model.py    # ML training pipeline
│   ├── app.py            # Streamlit application
│   └── model.pkl         # Trained ML model
│
├── requirements.txt
└── README.md

⚙️ Technologies Used
Layer	Technology
Data Processing	Python, Pandas
SQL Analytics	SQLite / PostgreSQL
Machine Learning	Scikit-learn
Model Storage	Joblib
Visualization	Streamlit, Plotly
Data Engineering	ETL Pipelines
Dashboard	Streamlit
🧠 AI Components
SQL Intelligence

Granularity transformation

Time-series joins

Aggregation modeling

ROAS computation

Machine Learning

Feature engineering

Classification modeling

Risk prediction

Probability scoring

Business Intelligence

KPI dashboards

Decision support

Operational insights

Performance tracking

🚀 How to Run the Project
1. Activate Environment
venv\Scripts\activate

2. Start Application
streamlit run src\app.py

🖥 Application Modules
📊 ROAS Dashboard

Daily Revenue

Daily Spend

Average ROAS

Date filters

Performance charts

Business KPIs

🚚 Delay Risk Predictor

Delivery delay probability

Risk classification

Operational decision support

Predictive analytics

📈 Business Use Cases
Marketing Team

Identify loss-making campaigns

Optimize ad spend

Improve ROI

Operations Team

Predict delivery delays

Allocate delivery partners

Reduce customer dissatisfaction

Management

Unified business view

Data-driven decisions

Strategic planning

🏆 Project Value

This project demonstrates:

✅ Data Engineering
✅ SQL Analytics
✅ Business Intelligence
✅ Machine Learning
✅ Model Deployment
✅ Dashboard Development
✅ End-to-End AI System
✅ Production Architecture
✅ Real-world Business Use Case

📚 Learning Outcomes

Full-stack data pipeline design

SQL analytical modeling

Machine learning lifecycle

Feature engineering

Predictive modeling

Dashboard engineering

Business intelligence systems

AI-driven decision platforms

📌 Resume / Portfolio Description

Built a full-stack AI-powered business decision platform integrating SQL analytics, machine learning prediction, and interactive dashboards to optimize marketing ROI and delivery operations for a Q-commerce platform.

🧑‍💻 Author

Guru Harrish
AI / Data Science Engineer
Full-Stack Data Science Developer
Business Intelligence Systems Developer

🔮 Future Enhancements

AI Chatbot (RAG System)

LLM Integration

PostgreSQL Production DB

Cloud Deployment

API Layer (FastAPI)

Authentication System

Role-based Dashboards

Real-time Data Pipelines

Microservices Architecture

📜 License

This project is for educational, portfolio, and demonstration purposes.