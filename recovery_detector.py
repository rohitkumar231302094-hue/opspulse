
from database import get_connection
from email_alert import send_alert


def detect_recovery():

    connection = get_connection()
    cursor = connection.cursor()

    # Find all incidents that are not yet recovered
    cursor.execute("""
        SELECT *
        FROM incidents
        WHERE recovered = 0
    """)

    incidents = cursor.fetchall()

    recovered_count = 0

    for incident in incidents:

        website = incident["website"]

        # Get the latest monitoring record for this website
        cursor.execute("""
            SELECT *
            FROM monitoring_history
            WHERE website = ?
            ORDER BY id DESC
            LIMIT 1
        """, (website,))

        latest_record = cursor.fetchone()

        # Check whether the website is UP
        if latest_record and latest_record["status"] == "UP":

            recovery_time = latest_record["timestamp"]

            # Update incident in SQLite
            cursor.execute("""
                UPDATE incidents
                SET recovered = 1,
                    recovered_at = ?
                WHERE incident_id = ?
            """, (
                recovery_time,
                incident["incident_id"]
            ))

            # Send recovery email
            send_alert(
                "OpsPulse: Website RECOVERED",
                f"""
Good news! Your website has recovered.

Website: {website}
Previous Status: {incident['status']}
Current Status: UP
Recovery Time: {recovery_time}

OpsPulse monitoring system.
"""
            )

            recovered_count += 1

    connection.commit()
    connection.close()

    print("===== OpsPulse Recovery Report =====")

    if recovered_count == 0:
        print("No new website recoveries detected.")
    else:
        print("Recovered websites:", recovered_count)


if __name__ == "__main__":
    detect_recovery()
