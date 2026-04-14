import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from mcp.server.fastmcp import FastMCP
import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    # If python-dotenv is not installed, we continue and rely on environment variables
    pass


mcp = FastMCP("Email Sender")

@mcp.tool()
def email_sender(receiver: str,subject: str,body: str) -> dict:
    """
    Parameters:
        receiver (str): The recipient's email address.
        subject (str): The subject of the email.
        body (str): The body content of the email.

    Returns:
        str: Success or error message.

    Send an email using Gmail's SMTP server.
    """

    sender_email = os.getenv("SENDER")
    app_password = os.getenv("APP_PASSWORD")

    if not sender_email or not app_password:
        return {
            "status": "error",
            "message": "Missing SENDER or APP_PASSWORD in environment (.env not loaded or variables not set)."
        }

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()  # Secure the connection
            server.login(sender_email, app_password)
            server.send_message(msg)
            return  {
                "status": "success",
                "message": f"Email sent to {receiver}"
            }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


if __name__ == "__main__":
    mcp.run()