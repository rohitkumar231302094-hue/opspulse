
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

# Load email credentials from .env
load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")


def send_alert(subject, message):

    if not SENDER_EMAIL or not RECEIVER_EMAIL or not APP_PASSWORD:
        print("Email configuration is missing!")
        return

    email = EmailMessage()
    email["Subject"] = subject
    email["From"] = SENDER_EMAIL
    email["To"] = RECEIVER_EMAIL
    email.set_content(message)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.send_message(email)

        print("Email alert sent successfully!")

    except Exception as error:
        print("Email sending failed:", error)


# Test email
if __name__ == "__main__":
    send_alert(
        "OpsPulse Test Alert",
        "Congratulations! Your OpsPulse email alert system is working."
    )