from email_sender import send_email
import fear_and_greed
import os
from dotenv import load_dotenv

load_dotenv()


def main():
    index = fear_and_greed.get()
    print(f"Current Fear and Greed Index\n{index.description}\n{round(index.value)}")
    
    send_email(
        subject = f"{os.getenv("EMAIL_SUBJECT")} {round(index.value)}",
        message = f"Today's Fear and Greed Index\n{index.description}\n{round(index.value)}\n{os.getenv("EMAIL_MESSAGE")}")

if __name__ == "__main__":
    main()