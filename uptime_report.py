
from database import get_connection


def generate_report():

    connection = get_connection()
    cursor = connection.cursor()

    # Read monitoring records from SQLite
    cursor.execute("""
        SELECT status
        FROM monitoring_history
    """)

    history = cursor.fetchall()

    connection.close()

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


if __name__ == "__main__":
    generate_report()
