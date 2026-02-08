import redis
import json
import sqlite3
import time

# --- 1. Database Connection Logic ---
def save_to_db(data, reason):
    """Saves fraudulent transactions to the SQLite database permanently."""
    try:
        conn = sqlite3.connect('fraud_records.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO alerts (user_id, amount, location, reason)
            VALUES (?, ?, ?, ?)
        ''', (data['user_id'], data['amount'], data['location'], reason))
        
        conn.commit()
        conn.close()
        print(f"📁 Successfully logged to Database: User {data['user_id']}")
    except Exception as e:
        print(f"❌ Database Error: {e}")

# --- 2. Redis Connection Setup ---
# Ensure your 'Redis Cube' window is running before starting this!
r = redis.Redis(host='localhost', port=6379, db=0)
p = r.pubsub()
p.subscribe('transactions')

print("🛡️ FinGuard Detector is active and listening for transactions...")

# --- 3. The Main Processing Loop ---
for message in p.listen():
    # We only care about actual messages, not subscription confirmations
    if message['type'] == 'message':
        # Convert the raw JSON text back into a Python Dictionary
        data = json.loads(message['data'])
        
        is_fraud = False
        reason = ""

        # --- BUSINESS LOGIC / FRAUD RULES ---
        
        # Rule 1: High Transaction Value
        if data['amount'] > 4000:
            is_fraud = True
            reason = "High Transaction Amount"

        # Rule 2: Location Anomaly (Suspicious if location is Unknown)
        elif data['location'] == "Unknown":
            is_fraud = True
            reason = "Suspicious Location"

        # --- ACTION PHASE ---
        if is_fraud:
            print(f"⚠️ FRAUD DETECTED: User {data['user_id']} | Amount: ${data['amount']} | Reason: {reason}")
            # SAVE TO SQLITE DATABASE
            save_to_db(data, reason)
        else:
            print(f"✅ Transaction Clear: User {data['user_id']} | ${data['amount']}")