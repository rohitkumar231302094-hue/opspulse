
import sqlite3

DATABASE_NAME = "opspulse.db"

def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection

def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    # Table for website monitoring records
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS monitoring_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website TEXT NOT NULL,
            status TEXT NOT NULL,
            status_code INTEGER,
            response_time_ms REAL,
            timestamp TEXT NOT NULL
        )
    """)

    # Table for website incidents
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            incident_id TEXT UNIQUE NOT NULL,
            website TEXT NOT NULL,
            status TEXT NOT NULL,
            http_code INTEGER,
            response_time_ms REAL,
            timestamp TEXT NOT NULL,
            recovered INTEGER DEFAULT 0,
            recovered_at TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("OpsPulse database tables created successfully!")

def save_monitoring_record(record):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO monitoring_history
        (website, status, status_code, response_time_ms, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        record["website"],
        record["status"],
        record["status_code"],
        record["response_time_ms"],
        record["timestamp"]
    ))

    connection.commit()
    connection.close()

    print("Monitoring record saved to SQLite!")

if __name__ == "__main__":
    create_tables()