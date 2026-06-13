import sqlite3
import os
from pathlib import Path
import pandas as pd
import json
import sqlite3


csv_files = Path.cwd() / 'data' / 'clean'
metadata = Path.cwd() / 'metadata'

metadata.mkdir(parents=True, exist_ok=True)
log_file = metadata / 'log_data.json'
print(log_file)
if log_file.is_file() :
    with open(log_file, 'r') as f :
        data = json.loads(f.read())
else :
    data = {
        "loaded_files": []
    }



conn = sqlite3.connect("../data/github_analytics.db")
print("Connected to DB")

cursor = conn.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS github_events(id INTEGER PRIMARY KEY,
    type TEXT,
    actor_id INTEGER,
    actor_login TEXT,
    repo_id INTEGER,
    repo_name TEXT,
    created_at TEXT,
    ingestion_timestamp TEXT Not Null)
""")

conn.commit()

print("Table is Created")

for file in Path.iterdir(csv_files) :
    if file.name in data['loaded_files'] :
        continue
    df = pd.read_csv(file)
    df.to_sql('github_events', conn, if_exists='append', index=False)
    for i, line in df.iterrows() :
        lst = line.tolist()
        if lst[0] == 'ids' :
            continue
        try :
            cursor.execute(
                f"""
                INSERT OR IGNORE INTO github_events(id,
                type,
                actor_id,
                actor_login,
                repo_id,
                repo_name,
                created_at,
                ingestion_timestamp)
                VALUES(?, ?, ?, ?, ?, ?, ?, ?)
            """, tuple(lst))
        except Exception as e:
            conn.rollback()
            raise RuntimeError(f"An error while Inserting records into the table {e}")
            continue
    conn.commit()
    data['loaded_files'].append(file.name)


cursor.close()
conn.close()

with open(str(log_file), 'w') as f :
    json.dump(data, f, indent=2)
