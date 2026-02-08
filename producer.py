import json
import time
import random
import redis

# Connect to Redis (Our high-speed bridge)
r = redis.Redis(host='localhost', port=6379, db=0)

def generate_transaction():
    while True:
        transaction = {
            "user_id": random.randint(100, 110),
            "amount": round(random.uniform(10.0, 5000.0), 2),
            "location": random.choice(["New York", "London", "Mumbai", "Tokyo", "Unknown"]),
            "timestamp": time.time()
        }
        # Send data to a "channel" called transactions
        r.publish('transactions', json.dumps(transaction))
        print(f"Sent: {transaction}")
        time.sleep(random.uniform(0.5, 2.0))

if __name__ == "__main__":
    generate_transaction()