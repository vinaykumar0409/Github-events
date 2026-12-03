"""Load clean GitHub event CSVs using one transaction per file."""
import csv
from contextlib import closing
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("ids", "types", "actor_id", "actor_login", "repo_id", "repo_name",
          "created_at", "ingestion_timestamp")


def load(clean_dir, database):
    with closing(sqlite3.connect(database)) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS github_events (
            id INTEGER PRIMARY KEY, type TEXT, actor_id INTEGER, actor_login TEXT,
            repo_id INTEGER, repo_name TEXT, created_at TEXT,
            ingestion_timestamp TEXT NOT NULL)""")
        for path in sorted(clean_dir.glob("*.csv")):
            with db, path.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.DictReader(stream)
                if not set(FIELDS).issubset(reader.fieldnames or ()):
                    raise ValueError(f"{path.name}: unexpected CSV header")
                for row in reader:
                    values = [row[key] for key in FIELDS]
                    values[0] = int(values[0])
                    db.execute("""INSERT INTO github_events
                        (id,type,actor_id,actor_login,repo_id,repo_name,created_at,ingestion_timestamp)
                        VALUES (?,?,?,?,?,?,?,?) ON CONFLICT(id) DO NOTHING""", values)


if __name__ == "__main__":
    load(ROOT / "data" / "clean", ROOT / "data" / "github_analytics.db")
