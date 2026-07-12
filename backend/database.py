import sqlite3
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_PATH = DATABASE_DIR / "drivesafe.db"

def connect_db():
    conn = sqlite3.connect(str(DATABASE_PATH))
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS drivers(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                status TEXT NOT NULL,
                time TEXT NOT NULL,
                transaction_hash TEXT NOT NULL
            )
        """)

def save_driver_record(name, status, transaction_hash="Pending"):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with connect_db() as conn:
        cursor = conn.execute("""
            INSERT INTO drivers(name, status, time, transaction_hash)
            VALUES (?, ?, ?, ?)
        """, (name, status, current_time, transaction_hash))
        return cursor.lastrowid

def get_records():
    with connect_db() as conn:
        rows = conn.execute("SELECT * FROM drivers ORDER BY id DESC").fetchall()
    return [dict(row) | {"driver": row["name"]} for row in rows]

def get_dashboard_stats():
    records = get_records()
    return {
        "total_drivers": len({r["name"] for r in records}),
        "today_alerts": sum(r["status"].lower() == "drowsy" for r in records),
        "safe_trips": sum(r["status"].lower() == "awake" for r in records),
        "blockchain_records": sum(r["transaction_hash"] != "Pending" for r in records)
    }

if __name__ == "__main__":
    create_table()
    print(get_records())
