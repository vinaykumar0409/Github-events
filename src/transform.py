import pandas as pd
import os
from pathlib import Path
from datetime import datetime
import json
from zoneinfo import ZoneInfo

ids = []
types = []
actor_id = []
actor_login = []
repo_id = []
repo_name = []
created_at = []
ingestion_timestamp = []

src = Path.cwd() / 'data' / 'raw'

cur_time = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%Y:%m:%d:%H:%M:%S")


records_written = 0
records_read = 0
duplicates_count = 0
invalid_records = 0
for file in Path.iterdir(src) :
    with open(file, 'r') as f :
        data = json.loads(f.read())
        for r in data :
            records_read += 1
            if r['id'] in ids :
                duplicates_count += 1
                continue
            ids.append(r['id'])
            types.append(r['type'])
            actor_id.append(r['actor'].get('id', ''))
            actor_login.append(r['actor'].get('display_login', ''))
            repo_id.append(r['repo'].get('id', ''))
            repo_name.append(r['repo'].get('name', ''))
            
            created_at.append(r['created_at'])
            ingestion_timestamp.append(cur_time)
            records_written += 1
            invalid =  actor_id[-1] and actor_login[-1] and repo_id[-1] and repo_name[-1]
            if not len(invalid) :
                invalid_records += 1

df = pd.DataFrame({"ids": ids,
"types": types,
"actor_id": actor_id,
"actor_login": actor_login,
"repo_id": repo_id,
"repo_name": repo_name,
"created_at": created_at,
"ingestion_timestamp": ingestion_timestamp})


timestamp = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%Y%m%d_%H%M%S")

target_dir = Path.cwd() / 'data' / 'clean' 
target_dir.mkdir(parents=True, exist_ok=True)
filename = 'events_result_' + str(timestamp) + '.csv'
target_file_path = target_dir / filename
print(f"Records Read : {records_read}")
print(f"Records Written : {records_written}")
print(f"Duplicates Removed : {duplicates_count}")
print(f"Invalid Records : {invalid_records}")
df.to_csv(target_file_path, index=False)
