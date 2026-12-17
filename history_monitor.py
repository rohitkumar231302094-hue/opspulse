
import httpx
import time
from database import save_monitoring_record
from datetime import datetime

from incident_detector import detect_incidents
from recovery_detector import detect_recovery


# Websites to monitor
websites = [
    "https://example.com",
    "https://www.google.com",
    "https://github.com"
]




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

        save_monitoring_record(record)

    # Step 2: Detect new incidents
    print("\n===== Checking Incidents =====")
    detect_incidents()

    # Step 3: Detect website recoveries
    print("\n===== Checking Recoveries =====")
    detect_recovery()

    print("\n===== OpsPulse Monitoring Completed =====")


if __name__ == "__main__":
    main()
