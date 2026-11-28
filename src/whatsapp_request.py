import requests
from dotenv import load_dotenv
import os

PHONE_NUMBER_ID = os.getenv("test_number")
token = os.getenv("token")
customer_number = os.getenv("recipient_number")

def sending_to_whatsapp(text):
   url = f"https://graph.facebook.com/v23.0/{PHONE_NUMBER_ID}/messages"
   payload = {
    "messaging_product": "whatsapp",
    "to": customer_number,
    "type": "text",
    "text": {
        "body": text
    }}
   
   response = requests.post(url, headers={"Authorization": f"Bearer {token}"}, json=payload)
   return response

if __name__ == "__main__":
   sending_to_whatsapp
