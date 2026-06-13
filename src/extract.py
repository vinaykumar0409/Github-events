import requests
import json
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import os
import time


base_url = "https://api.github.com"

headers = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2026-03-10"
    }

target_path = Path.cwd() / "data" / "raw"
target_path.mkdir(parents=True, exist_ok=True)

logs_path = Path.cwd() / "logs"
logs_path.mkdir(parents=True, exist_ok=True)


endpoint = '/events'

retry = 3

for __ in range(retry) :
    response = requests.get(f"{base_url}{endpoint}", headers= headers)
    data = response.json()
    if response.status_code == 200 :
        break
    else :
        timestamp = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%Y%m%d_%H%M%S")
        file_name = 'logs_' + str(timestamp)
        log_file_path = logs_path / file_name
        with open(log_file_path, 'w') as f :
            json.dump(data, f, indent=2)
            f.flush()
        size_bytes = log_file_path.stat().st_size
        print(f"Failed to fetched events")
        print(f"Saved to {log_file_path}")
        print(f"File size: {size_bytes//1024} KB")
    time.slee(2)


timestamp = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%Y%m%d_%H%M%S")

size_bytes = 0

if response.status_code == 200 :
    file_name = 'events_' + str(timestamp) + '.json'
    event_file_path = target_path / file_name
    with open(event_file_path, 'w') as f :
        json.dump(data, f, indent=2)
        f.flush()
    size_bytes = event_file_path.stat().st_size
    print(f"Fetched {len(data)} events")
    print(f"Saved to {event_file_path}")
    print(f"File size: {size_bytes//1024} KB")
else :
    file_name = 'logs_' + str(timestamp)
    log_file_path = logs_path / file_name
    with open(log_file_path, 'w') as f :
        json.dump(data, f, indent=2)
        f.flush()
    size_bytes = log_file_path.stat().st_size
    print(f"Failed to fetched events")
    print(f"Saved to {log_file_path}")
    print(f"File size: {size_bytes//1024} KB")

