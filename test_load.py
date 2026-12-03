from contextlib import closing
import sqlite3
import tempfile
import unittest
from pathlib import Path
from src.load import FIELDS, load


class ReplayTest(unittest.TestCase):
    def test_rollback_then_retry(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            db = root / "events.db"
            batch = root / "batch.csv"
            first = ",".join(FIELDS) + "\n1,PushEvent,2,user,3,repo,then,now\n"
            batch.write_text(first + "oops,PushEvent,2,user,3,repo,then,now\n")
            with self.assertRaises(ValueError):
                load(root, db)
            with closing(sqlite3.connect(db)) as conn:
                self.assertEqual(conn.execute("select count(*) from github_events").fetchone(), (0,))
            batch.write_text(first)
            load(root, db)
            load(root, db)
            with closing(sqlite3.connect(db)) as conn:
                self.assertEqual(conn.execute("select id,type from github_events").fetchall(), [(1, "PushEvent")])
