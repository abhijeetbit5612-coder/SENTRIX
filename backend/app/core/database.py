import sqlite3
import json
from datetime import datetime

DB_NAME = "sentrix.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scan_type TEXT NOT NULL,
            input_text TEXT NOT NULL,
            risk_level TEXT NOT NULL,
            warnings TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_scan(scan_type: str, input_text: str, risk_level: str, warnings: list):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO scans (scan_type, input_text, risk_level, warnings, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            scan_type,
            input_text,
            risk_level,
            json.dumps(warnings),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ),
    )
    conn.commit()
    conn.close()


def get_recent_scans(limit: int = 20):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM scans ORDER BY id DESC LIMIT ?",
        (limit,),
    )
    rows = cursor.fetchall()
    conn.close()

    results = []
    for row in rows:
        results.append({
            "id": row["id"],
            "scan_type": row["scan_type"],
            "input_text": row["input_text"],
            "risk_level": row["risk_level"],
            "warnings": json.loads(row["warnings"]),
            "created_at": row["created_at"],
        })
    return results


def get_stats():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) as total FROM scans")
    total = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) as high FROM scans WHERE risk_level = 'HIGH'")
    high = cursor.fetchone()["high"]

    cursor.execute("SELECT COUNT(*) as medium FROM scans WHERE risk_level = 'MEDIUM'")
    medium = cursor.fetchone()["medium"]

    cursor.execute("SELECT COUNT(*) as low FROM scans WHERE risk_level = 'LOW'")
    low = cursor.fetchone()["low"]

    conn.close()
    return {
        "total_scans": total,
        "high_risk": high,
        "medium_risk": medium,
        "safe_scans": low
    }


def clear_scans():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM scans")
    conn.commit()
    conn.close()