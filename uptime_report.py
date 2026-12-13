
import json

HISTORY_FILE = "monitoring_history.json"


def generate_report():
    with open(HISTORY_FILE, "r") as file:
        history = json.load(file)

    total_checks = len(history)

    successful_checks = 0
    failed_checks = 0

    for record in history:
        if record["status"] == "UP":
            successful_checks += 1
        else:
            failed_checks += 1

    if total_checks > 0:
        uptime = (successful_checks / total_checks) * 100
    else:
        uptime = 0

    print("===== OpsPulse Uptime Report =====")
    print("Total Checks:", total_checks)
    print("Successful Checks:", successful_checks)
    print("Failed Checks:", failed_checks)
    print("Uptime:", round(uptime, 2), "%")


generate_report()
