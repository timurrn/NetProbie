import sqlite3

DB_NAME = "netprobie.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device TEXT,
            network TEXT,
            ip TEXT,    
            wifi INTEGER,
            rssi INTEGER,
            internet INTEGER,
            dns INTEGER,
            status TEXT,
            code TEXT,
            diagnosis TEXT,
            recommendation TEXT,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()
    
def save_report_db(report):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO reports (
            device,
            network,
            ip,
            wifi,
            rssi,
            internet,
            dns,
            status,
            code,
            diagnosis,
            recommendation,
            timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?,?,?,?,?)
    """, (
        report["device"],
        report["network"],
        report["ip"],
        report["wifi"],
        report["rssi"],
        report["internet"],
        report["dns"],
        report["status"],
        report["code"],
        report["diagnosis"],
        report["recommendation"],
        report["timestamp"]
    ))

    conn.commit()
    conn.close()

def get_last_report_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            device,
            network,
            ip,
            wifi,
            rssi,
            internet,
            dns,
            status,
            code,
            diagnosis,
            recommendation,
            timestamp
        FROM reports
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()

    conn.close()

    if row is None:
        return None

    report = {
    "device": row[0],
    "network": row[1],
    "ip": row[2],

    "wifi": bool(row[3]),
    "rssi": row[4],
    "internet": bool(row[5]),
    "dns": bool(row[6]),

    "status": row[7],
    "code": row[8],
    "diagnosis": row[9],
    "recommendation": row[10],
    "timestamp": row[11]
    }
    return report

def get_history(limit=5):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            timestamp,
            status,
            code,
            diagnosis
        FROM reports
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    conn.close()

    history = []

    for row in rows:
        history.append({
            "timestamp": row[0],
            "status": row[1],
            "code": row[2],
            "diagnosis": row[3]
        })

    return history