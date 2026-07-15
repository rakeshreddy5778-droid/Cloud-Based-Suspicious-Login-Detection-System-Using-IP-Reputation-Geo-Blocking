import smtplib
import random
from email.mime.text import MIMEText
from config import EMAIL_ADDRESS, EMAIL_PASSWORD, SMTP_SERVER, SMTP_PORT


def send_otp(email):

    otp = str(random.randint(100000, 999999))

    subject = "Cloud Secure Login OTP"

    body = f"""
Cloud Login Detection System

Your OTP for login verification is:

{otp}

Do not share this OTP with anyone.
If you did not attempt login, ignore this email.
"""

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = email

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()

        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        server.send_message(msg)

        server.quit()

        return otp

    except Exception as e:
        print("OTP sending failed:", e)
        return None