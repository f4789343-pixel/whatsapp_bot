import requests
from dotenv import load_dotenv
import os

load_dotenv()

def sending_to_whatsapp(text, recipient=None):
    phone_number_id = os.getenv("test_number")
    token = os.getenv("token")
    customer_number = recipient or os.getenv("recipient_number")

    if not phone_number_id or not token or not customer_number:
        raise RuntimeError("WhatsApp credentials are not configured")

    url = f"https://graph.facebook.com/v23.0/{phone_number_id}/messages"
    payload = {
        "messaging_product": "whatsapp",
        "to": customer_number,
        "type": "text",
        "text": {"body": text},
    }

    response = requests.post(
        url,
        headers={"Authorization": f"Bearer {token}"},
        json=payload,
        timeout=30,
    )
    if hasattr(response, "raise_for_status"):
        response.raise_for_status()
    return response

if __name__ == "__main__":
    sending_to_whatsapp
