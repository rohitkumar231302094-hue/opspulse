
import json
from email_alert import send_alert

HISTORY_FILE = "monitoring_history.json"
INCIDENT_FILE = "incident_history.json"


def detect_incidents():

    # Read monitoring history
    with open(HISTORY_FILE, "r") as file:
        history = json.load(file)

    # Read existing incidents
    try:
        with open(INCIDENT_FILE, "r") as file:
            saved_incidents = json.load(file)

    except FileNotFoundError:
        saved_incidents = []

    # Store existing incident IDs
    existing_ids = {
        incident["incident_id"]
        for incident in saved_incidents
    }

    # Track the previous status of each website
    last_status = {}

    new_incidents = []

    for record in history:

        website = record["website"]
        current_status = record["status"]

        previous_status = last_status.get(website)

        # Create an incident only when a website
        # changes from UP to a failed status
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
                        "timestamp": record["timestamp"],
                        "recovered": False
                    }

                    saved_incidents.append(incident)
                    new_incidents.append(incident)

                    existing_ids.add(incident_id)

                    # Send email only for a new incident
                    send_alert(
                        "OpsPulse: Website DOWN",
                        f"""
Website: {website}
Status: {current_status}
HTTP Code: {record['status_code']}
Detected At: {record['timestamp']}

OpsPulse detected a new website incident.
Please investigate.
"""
                    )

        # Remember the latest status
        last_status[website] = current_status

    # Save incident history
    with open(INCIDENT_FILE, "w") as file:
        json.dump(saved_incidents, file, indent=4)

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
