
import sqlite3
from database import get_connection
from email_alert import send_alert


def detect_incidents():

    connection = get_connection()
    cursor = connection.cursor()

    # Read monitoring history from SQLite
    cursor.execute("""
        SELECT *
        FROM monitoring_history
        ORDER BY id ASC
    """)

    history = cursor.fetchall()

    # Read existing incidents from SQLite
    cursor.execute("""
        SELECT incident_id
        FROM incidents
    """)

    existing_ids = {
        row["incident_id"]
        for row in cursor.fetchall()
    }

    # Track previous website status
    last_status = {}

    new_incidents = []

    for record in history:

        website = record["website"]
        current_status = record["status"]
        previous_status = last_status.get(website)

        # Detect a new failure
        if current_status != "UP":

            if previous_status is None or previous_status == "UP":

                incident_id = (
                    website + "_" + record["timestamp"]
                )

                if incident_id not in existing_ids:

                    incident = {
                        "incident_id": incident_id,
                        "website": website,
                        "status": current_status,
                        "http_code": record["status_code"],
                        "response_time_ms": record["response_time_ms"],
                        "timestamp": record["timestamp"]
                    }

                    cursor.execute("""
                        INSERT INTO incidents
                        (incident_id, website, status, http_code,
                         response_time_ms, timestamp)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, (
                        incident["incident_id"],
                        incident["website"],
                        incident["status"],
                        incident["http_code"],
                        incident["response_time_ms"],
                        incident["timestamp"]
                    ))

                    new_incidents.append(incident)
                    existing_ids.add(incident_id)

        last_status[website] = current_status

    # Save all new incidents
    connection.commit()
    connection.close()

    # Send email alerts for new incidents
    for incident in new_incidents:

        send_alert(
            "OpsPulse: Website DOWN",
            f"""
Website: {incident['website']}
Status: {incident['status']}
HTTP Code: {incident['http_code']}
Detected At: {incident['timestamp']}

OpsPulse detected a new website incident.
Please investigate.
"""
        )

    print("===== OpsPulse Incident Report =====")

    if not new_incidents:
        print("No new incidents detected.")

    else:
        print("New incidents:", len(new_incidents))

        for incident in new_incidents:
            print("\nWebsite:", incident["website"])
            print("Status:", incident["status"])
            print("Detected At:", incident["timestamp"])


if __name__ == "__main__":
    detect_incidents()
