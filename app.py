import streamlit as st
import redis
import json
import pandas as pd
import sqlite3

# --- 1. Page Configuration ---
st.set_page_config(page_title="FinGuard Fraud Monitor", page_icon="🛡️", layout="wide")

st.title("🛡️ FinGuard: Real-Time Fraud Analytics & Persistence")

# --- 2. Connection to Redis (The Live Stream) ---
# Ensure your 'Redis Cube' (redis-server) is running!
try:
    r = redis.Redis(host='localhost', port=6379, db=0)
    p = r.pubsub()
    p.subscribe('transactions')
except Exception as e:
    st.error(f"Could not connect to Redis: {e}")

# --- 3. Sidebar Statistics ---
if 'data_list' not in st.session_state:
    st.session_state.data_list = []

st.sidebar.header("📊 Real-Time Metrics")
total_metric = st.sidebar.empty()
fraud_metric = st.sidebar.empty()
alert_box = st.sidebar.empty()

# --- 4. Main UI Layout ---
col1, col2 = st.columns([2, 1])

with col1:
    st.write("### 📡 Live Transaction Stream")
    table_placeholder = st.empty()

with col2:
    st.write("### 📜 SQL Database History")
    if st.button("Load History from SQLite"):
        conn = sqlite3.connect('fraud_records.db')
        # Logic: Query only the last 50 fraud alerts saved in the DB
        history_df = pd.read_sql_query("SELECT * FROM alerts ORDER BY timestamp DESC LIMIT 50", conn)
        st.dataframe(history_df)
        conn.close()

# --- 5. The Live Processing Loop ---
# This part updates the UI every time a message arrives
for message in p.listen():
    if message['type'] == 'message':
        new_tx = json.loads(message['data'])
        
        # Apply UI Logic for the Status Column
        if new_tx['amount'] > 4000:
            new_tx['Status'] = "⚠️ FRAUD"
        else:
            new_tx['Status'] = "✅ Safe"
            
        # Update Session State (Memory)
        st.session_state.data_list.insert(0, new_tx)
        
        # Calculate Stats for Sidebar
        total_val = len(st.session_state.data_list)
        fraud_val = sum(1 for d in st.session_state.data_list if d.get('Status') == "⚠️ FRAUD")

        # Update Sidebar Live
        total_metric.metric("Total Processed", total_val)
        fraud_metric.metric("Fraud Alerts", fraud_val)
        
        if fraud_val > 0:
            alert_box.error(f"Security Alert: {fraud_val} frauds detected!")

        # Format and Style the Live Table
        df = pd.DataFrame(st.session_state.data_list[:10])
        
        def color_status(val):
            color = 'red' if val == "⚠️ FRAUD" else 'green'
            return f'color: {color}; font-weight: bold'

        styled_df = df.style.applymap(color_status, subset=['Status'])
        table_placeholder.dataframe(styled_df, use_container_width=True)