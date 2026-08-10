import smtplib

from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from config import EMAIL_ADDRESS, EMAIL_APP_PASSWORD, EMAIL_RECIPIENT


def send_email(subject, body):

    message = MIMEMultipart()

    message["From"] = EMAIL_ADDRESS
    message["To"] = EMAIL_RECIPIENT
    message["Subject"] = subject

    message.attach(
        MIMEText(
            body,
            "plain"
        )
    )

    try:

        print("Connecting to Gmail...")
        print("Sender:", EMAIL_ADDRESS)

        server = smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465
        )

        print("Logging in...")

        server.login(
            EMAIL_ADDRESS,
            EMAIL_APP_PASSWORD
        )

        print("Sending email...")

        server.send_message(
            message
        )

        server.quit()

        print("Email sent successfully")


    except Exception as e:

        print(
            "Email error:",
            e
        )