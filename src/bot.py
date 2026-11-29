from fastapi import FastAPI, Request, Query
import requests
from dotenv import load_dotenv
import os
from src.whatsapp_request import sending_to_whatsapp

load_dotenv()
app = FastAPI()

VERIFY_TOKEN = os.getenv("token")

@app.get("/webhook")
async def verify(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_verify_token: str = Query(None, alias="hub.verify_token"),
    hub_challenge: str = Query(None, alias="hub.challenge"),
):
    if hub_verify_token == VERIFY_TOKEN:
        try:
            return int(hub_challenge)
        except (TypeError, ValueError):
            return {"error": "Invalid challenge"}

    return {"error": "Invalid token"}

@app.post("/webhook")
async def webhook(request: Request):
    payload = await request.json()

    try:
        message = payload["entry"][0]["changes"][0]["value"]["messages"][0]
        customer_number = message["from"]
        incoming_text = message["text"]["body"]
    except (KeyError, IndexError, TypeError):
        return {"status": "ok"}

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return {"status": "error", "error": "OPENROUTER_API_KEY is not configured"}

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json={
                "model": "openrouter/free",
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant"},
                    {"role": "user", "content": incoming_text},
                ],
            },
            timeout=30,
        )
        response.raise_for_status()
        result = response.json()
        reply = result["choices"][0]["message"]["content"]
    except (requests.RequestException, ValueError, KeyError, IndexError) as exc:
        return {"status": "error", "error": str(exc)}

    sending_to_whatsapp(reply)
    return {"status": "ok"}

