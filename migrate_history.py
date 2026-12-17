
import json
from database import get_connection

HISTORY_FILE = "monitoring_history.json"

ALLOWED_WEBSITES = {
    "https://example.com",
    "https://www.google.com",
    "https://github.com"
}


def migrate_history():

    with open(HISTORY_FILE, "r") as file:
        history = json.load(file)

    connection = get_connection()
    cursor = connection.cursor()

    imported = 0
    skipped = 0

    for record in history:

        if record["website"] not in ALLOWED_WEBSITES:
            skipped += 1
            continue

        # Avoid importing an existing record twice
        cursor.execute("""
            SELECT id
            FROM monitoring_history
            WHERE website = ? AND timestamp = ?
        """, (record["website"], record["timestamp"]))

        if cursor.fetchone():
            skipped += 1
            continue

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

        imported += 1

    connection.commit()
    connection.close()

    print("===== History Migration Report =====")
    print("Imported records:", imported)
    print("Skipped records:", skipped)


if __name__ == "__main__":
    migrate_history()
