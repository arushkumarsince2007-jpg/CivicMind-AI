import smtplib
from email.mime.text import MIMEText
import os

EMAIL = os.getenv("SENDER_EMAIL")
PASSWORD = os.getenv("SENDER_PASSWORD")

def send_complaint(authority, complaint_text):

    msg = MIMEText(complaint_text)
    msg["Subject"] = "Civic Complaint Submission"
    msg["From"] = EMAIL
    msg["To"] = authority["email"]

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)
        server.quit()

        return "Complaint Sent Successfully"

    except Exception as e:
        return f"Failed to Send: {str(e)}"