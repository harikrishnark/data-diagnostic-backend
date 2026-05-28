import json
import sqlite3
import os

DB_FILE = "diagnostics.db"
LOG_FILE = "server_logs.json"

def setup_database():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Create a table for errors and bottlenecks
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS system_bottlenecks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        level TEXT,
        method TEXT,
        endpoint TEXT,
        status_code INTEGER,
        response_time_ms INTEGER,
        issue_type TEXT
    )
    ''')
    conn.commit()
    return conn

def parse_and_store_logs(conn):
    if not os.path.exists(LOG_FILE):
        print(f"Error: {LOG_FILE} not found. Run log_generator.py first.")
        return
        
    with open(LOG_FILE, 'r') as f:
        logs = json.load(f)
        
    cursor = conn.cursor()
    anomalies_found = 0
    
    for log in logs:
        issue_type = None
        
        # Rule 1: High severity errors (5xx)
        if log['status_code'] >= 500:
            issue_type = "SERVER_ERROR"
            
        # Rule 2: Performance bottleneck (Response > 1000ms)
        elif log['response_time_ms'] > 1000:
            issue_type = "PERFORMANCE_TIMEOUT"
            
        # If it's an anomaly, insert it into the diagnostic database
        if issue_type:
            cursor.execute('''
            INSERT INTO system_bottlenecks 
            (timestamp, level, method, endpoint, status_code, response_time_ms, issue_type)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                log['timestamp'],
                log['level'],
                log['method'],
                log['endpoint'],
                log['status_code'],
                log['response_time_ms'],
                issue_type
            ))
            anomalies_found += 1
            
    conn.commit()
    print(f"Parsing complete. Detected and stored {anomalies_found} system bottlenecks.")

if __name__ == "__main__":
    db_conn = setup_database()
    parse_and_store_logs(db_conn)
    db_conn.close()
