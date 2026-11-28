from fastapi import FastAPI, HTTPException, Request
from openrouter import OpenRouter
import requests
from dotenv import load_dotenv
import os
from src.whatsapp_request import sending_to_whatsapp

load_dotenv()
app = FastAPI()

PHONE_NUMBER_ID = os.getenv("test_number")
token = os.getenv("token")
customer_number = os.getenv("recipient_number")

client = OpenRouter(api_key=os.getenv("OPENROUTER_API_KEY"))


@app.post("/webhook")
async def webhook(requests:Request):
  response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"},
    json={
        "model": "openrouter/free",
        "messages": [{"role": "system", "content":"You are a helpful assistant"},
                     {"role": "user", "content": "Hi?"}],
    },)
  result = response.json()
  reply = result["choices"][0]["message"]["content"]
  sending_to_whatsapp(reply)
  return {"response": reply}

  
  
  



  

