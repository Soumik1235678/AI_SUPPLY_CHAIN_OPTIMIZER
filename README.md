# AI-Driven Smart E-Commerce Inventory & Price Optimizer

An automated, intelligent retail supply chain solution that integrates a relational database pipeline with a machine learning engine to forecast product demand and dynamically optimize shelf prices in real time.

---

## 🚀 Key Features

- **Automated Sales Forecasting (ML Engine):** Utilizes a Trained Random Forest Regressor model to analyze historical transactions, tracking seasonal fluctuations and weekly purchase spikes.
- **Dynamic Pricing Engine (AI Rules):** Simulates supply-and-demand strategies by automatically executing a 10% price markup on low-stock/high-demand items, and a 15% promotional markdown on overstocked items.
- **Live Transactional SQL Pipeline:** Complete relational database management to handle product updates, operational stock logs, and live inventory snapshots.
- **Interactive Management Dashboard:** A responsive, pure-Python web user interface built with Streamlit allowing admin users to dynamically change stock metrics and trigger instant model re-calculations.

---

## 🛠️ System Architecture

The project decouples data storage, processing logic, and the presentation layer to ensure scalable deployment:

1. **Database Layer:** SQLite relational storage (`inventory_system.db`) managing baseline records.
2. **Analysis/AI Layer:** Scikit-Learn pipeline processing structural numerical arrays.
3. **Application Layer:** Streamlit runtime displaying real-time responsive evaluations.

---

## 📦 Project Directory Structure

```text
AI_Inventory_Optimizer/
│
├── app.py                        # Streamlit web application interface
├── requirements.txt              # Required project external libraries
├── demand_forecast_model.pkl     # Pre-trained Random Forest ML Model
├── model_features.pkl            # Serialized feature list for model pipelines
└── inventory_system.db           # SQLite Relational Database
