"""B1: the fixed `ask` function for an async Telegram bot."""

import os

import httpx

URL = os.environ.get("MODEL_URL", "https://api.example.com/v1/chat/completions")
MODEL = os.environ.get("MODEL_NAME", "example-model")
KEY = os.environ.get("MODEL_API_KEY", "")


# Create one client when the bot starts and pass it in, so connections are reused.
async def ask(client: httpx.AsyncClient, text: str) -> str:
    try:
        r = await client.post(
            URL,
            json={"model": MODEL,
                  "messages": [{"role": "user", "content": text}]},
            headers={"Authorization": f"Bearer {KEY}"},
            timeout=30,
        )
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
    except (httpx.HTTPError, KeyError, IndexError):
        return "Sorry, please try again later."
