import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

def send_real_email():
    # Load environment variables from .env file
    load_dotenv()

    # --- LOADED FROM .ENV ---
    SENDER_EMAIL = os.getenv("SENDER_EMAIL")
    APP_PASSWORD = os.getenv("APP_PASSWORD") 
    RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")
    # ---------------------------------

    msg = EmailMessage()
    msg.set_content('Hello! This is a real email sent from a Python script.')
    msg['Subject'] = 'Hello from Python (Real Email)'
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL

    try:
        print("Connecting to Gmail's SMTP server...")
        # Use port 587 for TLS
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        
        # Start TLS encryption
        print("Starting TLS encryption...")
        server.starttls()
        
        # Log in to the server
        print("Logging in...")
        server.login(SENDER_EMAIL, APP_PASSWORD)
        
        # Send the email
        print("Sending email...")
        server.send_message(msg)
        
        server.quit()
        print(f"\nSuccess! Real email sent to {RECEIVER_EMAIL}")
    except Exception as e:
        print(f"\nFailed to send email. Error: {e}")
        print("\nIMPORTANT TROUBLESHOOTING:")
        print("1. Did you replace 'your_email@gmail.com' and 'your_app_password_here' in the script?")
        print("2. Make sure you are using an 'App Password' and NOT your regular Gmail password.")
        print("3. To generate an App Password, go to your Google Account -> Security -> 2-Step Verification -> App passwords.")

if __name__ == '__main__':
    send_real_email()
