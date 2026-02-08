# 🛡️ FinGuard: Real-Time Fraud Detection System

**FinGuard** is a high-performance, distributed data pipeline designed to detect fraudulent financial transactions in real-time. This project was developed as an MCA Final Year Major Project to demonstrate expertise in **Distributed Systems**, **Message Brokering**, and **Real-Time Data Visualization**.

---

## 🚀 Key Features
* **Real-Time Processing:** Uses Redis Pub/Sub architecture for sub-millisecond data transmission.
* **Automated Fraud Scoring:** Implements a rules-based engine to flag high-risk transactions (e.g., high amounts or suspicious locations).
* **Interactive Dashboard:** A live web interface built with Streamlit to monitor system metrics and live traffic.
* **Data Persistence:** Integrates SQLite for long-term archival of fraudulent activities.
* **Microservices Architecture:** Decoupled Producer, Detector, and Dashboard components.

---

## 🛠️ Tech Stack
* **Language:** Python 3.10+
* **Message Broker:** Redis
* **Database:** SQLite3
* **Frontend/UI:** Streamlit
* **Data Analysis:** Pandas

---

## 📸 System Architecture


1.  **Producer:** Simulates a stream of banking transactions.
2.  **Redis:** Acts as the central nervous system (Message Broker).
3.  **Detector:** The analysis engine that flags fraud and writes to the DB.
4.  **Dashboard:** The monitoring UI that pulls data from Redis and SQLite.

---

