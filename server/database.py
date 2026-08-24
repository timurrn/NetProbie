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
            latency INTEGER,
            packet_loss INTEGER,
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
            latency,
            packet_loss,
            status,
            code,
            diagnosis,
            recommendation,
            timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?,?,?,?,?,?,?)
    """, (
        report["device"],
        report["network"],
        report["ip"],
        report["wifi"],
        report["rssi"],
        report["internet"],
        report["dns"],
        report["latency"],
        report["packet_loss"],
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
            latency,
            packet_loss,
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

        "latency": row[7],
        "packet_loss": row[8],

        "status": row[9],
        "code": row[10],
        "diagnosis": row[11],
        "recommendation": row[12],
        "timestamp": row[13]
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
            diagnosis,
            latency,
            packet_loss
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
            "diagnosis": row[3],
            "latency": row[4],
            "packet_loss": row[5]
        })

    return history

def migrate_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(reports)")
    columns = [row[1] for row in cursor.fetchall()]

    if "latency" not in columns:
        cursor.execute(
            "ALTER TABLE reports ADD COLUMN latency INTEGER"
        )

    if "packet_loss" not in columns:
        cursor.execute(
            "ALTER TABLE reports ADD COLUMN packet_loss INTEGER"
        )

    conn.commit()
    conn.close()