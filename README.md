# Data Diagnostic & Observability Backend

![Status](https://img.shields.io/badge/Status-Active-emerald)
![Python](https://img.shields.io/badge/Backend-Python-3776AB?logo=python)
![Database](https://img.shields.io/badge/Database-SQLite%20%7C%20SQL-003B57?logo=sqlite)

A backend data parsing and diagnostic tool designed to simulate the automated analysis of high-volume server logs. This project demonstrates backend data processing, automated issue flagging (QA Automation), and database architecture for observability.

## 🚀 Features

- **Automated Log Generation:** Simulates a live production environment by generating high-volume JSON logs with varying HTTP status codes and response times.
- **Diagnostic Parser:** Automatically parses raw logs and filters for anomalies based on predefined QA rules (e.g., HTTP 5xx errors or response times > 1000ms).
- **SQL Data Observability:** Inserts flagged bottlenecks into a relational SQLite database.
- **Telemetry Queries:** Includes complex SQL queries to identify the most unstable API endpoints and track average latency.

## 🛠️ Architecture

- `log_generator.py`: Generates the simulated `server_logs.json` file.
- `parser.py`: The core QA automation engine that reads the JSON file, filters anomalies, and populates the `diagnostics.db` database.
- `queries.sql`: Contains the analytical SQL commands used to generate observability reports.

## ⚙️ How to Run Locally

### 1. Generate the Logs
```bash
python3 log_generator.py
```
*This will create a `server_logs.json` file containing 1000 simulated API requests.*

### 2. Run the Diagnostic Parser
```bash
python3 parser.py
```
*This will parse the JSON, identify server errors and performance bottlenecks, and insert them into the `diagnostics.db` SQLite database.*

### 3. Analyze the Data
You can run the queries found in `queries.sql` using any SQLite viewer or the command line to analyze the system's stability metrics.

---
*Created by Harikrishna Raj*
*Berlin, Germany*
