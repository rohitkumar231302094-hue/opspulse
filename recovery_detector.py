
import json
from email_alert import send_alert

HISTORY_FILE = "monitoring_history.json"
INCIDENT_FILE = "incident_history.json"


def detect_recovery():

    # Read monitoring history
    with open(HISTORY_FILE, "r") as file:
        history = json.load(file)

    # Read incident history
    with open(INCIDENT_FILE, "r") as file:
        incidents = json.load(file)

    # Find the latest status of every website
    latest_status = {}

    for record in history:
        latest_status[record["website"]] = record

    recovered_count = 0

    # Check whether an incident has recovered
    for incident in incidents:

        website = incident["website"]

        if not incident.get("recovered", False):

            latest_record = latest_status.get(website)

            if latest_record and latest_record["status"] == "UP":

                incident["recovered"] = True
                incident["recovered_at"] = latest_record["timestamp"]

                # Send recovery email
                send_alert(
                    "OpsPulse: Website RECOVERED",
                    f"""
Good news! Your website has recovered.

Website: {website}
Previous Status: DOWN
Current Status: UP
Recovery Time: {latest_record['timestamp']}

OpsPulse monitoring system.
"""
                )

                recovered_count += 1

    # Save updated incident history
    with open(INCIDENT_FILE, "w") as file:
        json.dump(incidents, file, indent=4)

    print("===== OpsPulse Recovery Report =====")

    if recovered_count == 0:
        print("No new website recoveries detected.")
    else:
        print("Recovered websites:", recovered_count)


if __name__ == "__main__":
    detect_recovery()
