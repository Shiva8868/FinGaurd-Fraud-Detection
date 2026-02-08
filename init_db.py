import sqlite3

def setup_database():
    # This creates a file named fraud_records.db in your folder
    conn = sqlite3.connect('fraud_records.db')
    cursor = conn.cursor()
    
    # Create a table to store only fraudulent transactions
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            location TEXT,
            reason TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()
    print("✅ Database 'fraud_records.db' created successfully!")

if __name__ == "__main__":
    setup_database()