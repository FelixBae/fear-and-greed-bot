import smtplib
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv

load_dotenv()

sender = os.getenv("EMAIL_SENDER")
receiver = os.getenv("EMAIL_RECEIVER")
password = os.getenv("EMAIL_PASSWORD")
smtp_server = os.getenv("SMTP_SERVER")
smtp_port = int(os.getenv("SMTP_PORT"))


def _create_email_object(subject: str, message: str) -> MIMEText:
    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver
    return msg


def send_email(subject: str, message: str):
    
    msg = _create_email_object(subject, message)
    
    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)
        
    print("E-Mail has been send!")