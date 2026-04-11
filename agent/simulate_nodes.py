import requests
import time
import random
import uuid
from datetime import datetime, UTC

BACKEND_URL = "http://localhost:8000"

# Define virtual nodes
NODES = [
    {"id": str(uuid.uuid4()), "name": "Virtual-Node-Alpha"},
    {"id": str(uuid.uuid4()), "name": "Virtual-Node-Beta"},
    {"id": str(uuid.uuid4()), "name": "Virtual-Node-Gamma"},
]

def register_nodes():
    for node in NODES:
        try:
            # Added trailing slash to match FastAPI routing
            requests.post(f"{BACKEND_URL}/nodes/register/", json={
                "node_id": node['id'],
                "hostname": node['name'],
                "ip_address": "127.0.0.1"
            })
            print(f"✅ Registered {node['name']}")
        except Exception as e:
            print(f"❌ Failed to register {node['name']}: {e}")

def send_metrics():
    while True:
        for node in NODES:
            payload = {
                "node_id": node['id'],
                "cpu_percent": round(random.uniform(5, 95), 2),
                "ram_percent": round(random.uniform(10, 85), 2),
                "disk_percent": 45.0,
                "timestamp": datetime.now(UTC).isoformat()
            }
            try:
                # Added trailing slash to match FastAPI routing
                requests.post(f"{BACKEND_URL}/metrics/", json=payload)
                print(f"📊 Sent for {node['name']}: CPU {payload['cpu_percent']}%")
            except Exception as e:
                print(f"⚠️ Error sending for {node['name']}: {e}")
        time.sleep(5)

if __name__ == '__main__':
    register_nodes()
    send_metrics()
