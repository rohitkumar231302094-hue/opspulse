
import json

HISTORY_FILE = "monitoring_history.json"


def generate_website_report():
    with open(HISTORY_FILE, "r") as file:
        history = json.load(file)

    websites = {}

    for record in history:
        website = record["website"]

        if website not in websites:
            websites[website] = {
                "total": 0,
                "successful": 0,
                "failed": 0
            }

        websites[website]["total"] += 1

        if record["status"] == "UP":
            websites[website]["successful"] += 1
        else:
            websites[website]["failed"] += 1

    print("===== OpsPulse Individual Website Report =====")

    for website, data in websites.items():
        uptime = (data["successful"] / data["total"]) * 100

        print("\nWebsite:", website)
        print("Total Checks:", data["total"])
        print("Successful:", data["successful"])
        print("Failed:", data["failed"])
        print("Uptime:", round(uptime, 2), "%")


generate_website_report()
