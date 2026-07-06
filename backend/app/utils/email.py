import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from app.core.config import settings


class EmailService:
    """
    Email Utility
    """

    @staticmethod
    def send_email(
        to_email: str,
        subject: str,
        message: str,
    ):
        """
        Send an email.
        """

        try:
            email = MIMEMultipart()

            email["From"] = settings.EMAIL_USERNAME
            email["To"] = to_email
            email["Subject"] = subject

            email.attach(
                MIMEText(
                    message,
                    "plain",
                )
            )

            server = smtplib.SMTP(
                settings.EMAIL_HOST,
                settings.EMAIL_PORT,
            )

            server.starttls()

            server.login(
                settings.EMAIL_USERNAME,
                settings.EMAIL_PASSWORD,
            )

            server.sendmail(
                settings.EMAIL_USERNAME,
                to_email,
                email.as_string(),
            )

            server.quit()

            return True

        except Exception as e:
            print(f"Email Error: {e}")
            return False