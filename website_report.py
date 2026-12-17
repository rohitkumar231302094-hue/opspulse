
from database import get_connection


def generate_website_report():

    connection = get_connection()
    cursor = connection.cursor()

    # Read monitoring records from SQLite
    cursor.execute("""
        SELECT website, status
        FROM monitoring_history
        ORDER BY id ASC
    """)

    history = cursor.fetchall()

    connection.close()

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

    if not websites:
        print("No monitoring records found.")
        return

    for website, data in websites.items():

        uptime = (
            data["successful"] / data["total"]
        ) * 100

        print("\nWebsite:", website)
        print("Total Checks:", data["total"])
        print("Successful:", data["successful"])
        print("Failed:", data["failed"])
        print("Uptime:", round(uptime, 2), "%")


if __name__ == "__main__":
    generate_website_report()
