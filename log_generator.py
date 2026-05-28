import json
import random
import time
from datetime import datetime, timedelta

def generate_logs(filename="server_logs.json", num_entries=1000):
    endpoints = ["/api/v1/users", "/api/v1/auth", "/api/v1/orders", "/api/v1/payments", "/health"]
    methods = ["GET", "POST", "PUT", "DELETE"]
    statuses = [200, 200, 200, 201, 400, 401, 403, 404, 500, 502, 503]
    
    logs = []
    base_time = datetime.now() - timedelta(days=1)
    
    for i in range(num_entries):
        status = random.choice(statuses)
        level = "ERROR" if status >= 400 else "INFO"
        
        # Simulate timeouts or slow queries for 500 errors
        response_time = random.randint(20, 200)
        if status >= 500:
            response_time = random.randint(2000, 5000)
            
        log_entry = {
            "timestamp": (base_time + timedelta(minutes=i*2)).isoformat(),
            "level": level,
            "method": random.choice(methods),
            "endpoint": random.choice(endpoints),
            "status_code": status,
            "response_time_ms": response_time,
            "client_ip": f"192.168.1.{random.randint(1, 255)}",
            "message": f"Request to {random.choice(endpoints)} completed with status {status}"
        }
        logs.append(log_entry)
        
    with open(filename, 'w') as f:
        json.dump(logs, f, indent=4)
        
    print(f"Successfully generated {num_entries} log entries in {filename}")

if __name__ == "__main__":
    generate_logs()
