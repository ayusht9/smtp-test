import smtplib
from email.message import EmailMessage

def send_test_email():
    msg = EmailMessage()
    msg.set_content('Hello!')
    msg['Subject'] = 'Hello'
    msg['From'] = 'test@localhost'
    msg['To'] = 'akywwe@gmail.com'

    # smtp4dev usually runs on port 25 by default, but sometimes 2525 is used
    ports_to_try = [25, 2525]
    
    for port in ports_to_try:
        try:
            print(f"Attempting to connect to smtp4dev on localhost:{port}...")
            server = smtplib.SMTP('localhost', port)
            server.send_message(msg)
            server.quit()
            print(f"Success! Email sent to akywwe@gmail.com via port {port}.")
            return
        except ConnectionRefusedError:
            print(f"Connection refused on port {port}. Is smtp4dev running?")
        except Exception as e:
            print(f"An error occurred on port {port}: {e}")
            
    print("\nFailed to connect to smtp4dev on any default port. Please ensure it is running.")

if __name__ == '__main__':
    send_test_email()
