import streamlit as st
import sqlite3
import pandas as pd
import joblib

st.set_page_config(page_title="AI Supply Chain Optimizer", layout="wide")
st.title("📦 AI-Driven Smart E-Commerce Inventory & Price Optimizer")

# Load trained ML elements downloaded from Colab
try:
    model = joblib.load('demand_forecast_model.pkl')
    model_features = joblib.load('model_features.pkl')
except FileNotFoundError:
    st.error("Error: Missing ML model files! Make sure 'demand_forecast_model.pkl' and 'model_features.pkl' are in this exact folder.")

# Helper to fetch records from the SQLite database
def get_db_data():
    conn = sqlite3.connect('inventory_system.db')
    df_prod = pd.read_sql_query("SELECT * FROM products", conn)
    conn.close()
    return df_prod

df_products = get_db_data()

# --- SIDEBAR: Live Update Mechanics ---
st.sidebar.header("Update System Inventory")
selected_prod_name = st.sidebar.selectbox("Select Product to Modify", df_products['product_name'])
new_stock = st.sidebar.number_input("Update Stock Level", min_value=0, value=10)
new_price = st.sidebar.number_input("Update Shelf Price ($)", min_value=1.0, value=50.0)

if st.sidebar.button("Update Database Record"):
    conn = sqlite3.connect('inventory_system.db')
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE products 
        SET stock_quantity = ?, current_price = ? 
        WHERE product_name = ?""", (new_stock, new_price, selected_prod_name))
    conn.commit()
    conn.close()
    st.sidebar.success(f"Updated {selected_prod_name} live in SQL!")
    df_products = get_db_data() # Refresh dataframe

# --- MAIN DASHBOARD INTERFACE ---
st.subheader("📋 Current Warehouse Stock & AI Optimization Log")

recommendations = []
for index, row in df_products.iterrows():
    # Build feature structure match for model input
    input_data = {feat: 0 for feat in model_features}
    input_data['product_id'] = row['product_id']
    input_data['price_at_sale'] = row['current_price']
    input_data['stock_quantity'] = row['stock_quantity']
    input_data['day_of_week'] = 2 # Mid-week baseline evaluation
    input_data['month'] = 5       # Month context
    
    cat_col = f"category_{row['category']}"
    if cat_col in input_data:
        input_data[cat_col] = 1
        
    input_df = pd.DataFrame([input_data])[model_features]
    
    # Predict weekly demand using the model trained in Colab
    predicted_demand = int(model.predict(input_df)[0] * 7)
    
    # Optimization logic based on model output + SQL data
    if row['stock_quantity'] < predicted_demand:
        rec_action = "⚠️ Restock Immediately"
        price_strategy = row['current_price'] * 1.10
        reason = "Stock lower than forecasted 7-day demand. Increased price slightly."
    elif row['stock_quantity'] > (predicted_demand * 3):
        rec_action = "🛑 Liquidate Overstock"
        price_strategy = row['current_price'] * 0.85
        reason = "Severe excess stock detected. Applied discount optimization."
    else:
        rec_action = "✅ Stable Asset"
        price_strategy = row['current_price']
        reason = "Inventory levels matching consumer demand models perfectly."
        
    recommendations.append({
        "Product ID": row['product_id'],
        "Name": row['product_name'],
        "Stock Left": row['stock_quantity'],
        "Current Price": f"${row['current_price']:.2f}",
        "Predicted 7-Day Demand": predicted_demand,
        "AI Status Recommendation": rec_action,
        "Optimized Target Price": f"${price_strategy:.2f}",
        "Context Strategy": reason
    })

rec_df = pd.DataFrame(recommendations)
st.dataframe(rec_df)

# Metric summaries
col1, col2 = st.columns(2)
with col1:
    st.metric(label="Total SKUs Tracked", value=len(df_products))
with col2:
    critical_alerts = sum(1 for r in recommendations if "Restock" in r["AI Status Recommendation"])
    st.metric(label="Critical Restock System Warnings", value=critical_alerts)