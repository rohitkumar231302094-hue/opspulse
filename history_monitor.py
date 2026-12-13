
import httpx
import time
import json
from datetime import datetime

from incident_detector import detect_incidents
from recovery_detector import detect_recovery


# Websites to monitor
websites = [
    "https://example.com",
    "https://www.google.com",
    "https://github.com"
]

HISTORY_FILE = "monitoring_history.json"


def check_website(url):

    start_time = time.perf_counter()

    try:
        response = httpx.get(
            url,
            timeout=5,
            follow_redirects=True
        )

        end_time = time.perf_counter()

        response_time = round(
            (end_time - start_time) * 1000, 2
        )

        if response.is_success:
            status = "UP"
        else:
            status = "HTTP_ERROR"

        status_code = response.status_code

    except httpx.RequestError:
        end_time = time.perf_counter()

        response_time = round(
            (end_time - start_time) * 1000, 2
        )

        status = "DOWN"
        status_code = None

    record = {
        "website": url,
        "status": status,
        "status_code": status_code,
        "response_time_ms": response_time,
        "timestamp": datetime.now().astimezone().isoformat()
    }

    return record


def save_history(record):

    try:
        with open(HISTORY_FILE, "r") as file:
            history = json.load(file)

    except FileNotFoundError:
        history = []

    history.append(record)

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)

    print("Monitoring record saved successfully!")


def main():

    print("===== OpsPulse Monitoring System =====")

    # Step 1: Monitor websites
    for website in websites:

        record = check_website(website)

        print("\nWebsite:", record["website"])
        print("Status:", record["status"])
        print("HTTP Code:", record["status_code"])
        print("Response Time:", record["response_time_ms"], "ms")
        print("Timestamp:", record["timestamp"])

        save_history(record)

    # Step 2: Detect new incidents
    print("\n===== Checking Incidents =====")
    detect_incidents()

    # Step 3: Detect website recoveries
    print("\n===== Checking Recoveries =====")
    detect_recovery()

    print("\n===== OpsPulse Monitoring Completed =====")


if __name__ == "__main__":
    main()
