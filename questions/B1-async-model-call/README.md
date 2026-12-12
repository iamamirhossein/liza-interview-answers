# B1 — Calling a model from an async Telegram bot

## Question (verbatim)

This code calls a model in an async Telegram bot. List at least 3 problems and how to fix them:

```python
async def ask(text):
    r = requests.post(URL, json={"model": MODEL,
        "messages": [{"role": "user", "content": text}]},
        headers={"Authorization": KEY})
    return r.json()["choices"][0]["message"]["content"]
```

## My answer

1- there is no try/except to handle error to process 429 or 5xx or...

2- there is a blocker in "requests" because it's synchronous, we can use httpx.AsyncClient

3- we might can have request timeout and max retry

## Extra problems (suggested by AI: Claude Code)

| # | Problem | Fix |
|---|---|---|
| 4 | **Unsafe parsing.** `["choices"][0]["message"]["content"]` raises `KeyError` / `IndexError` on an error body or an empty `choices`. | Catch those errors too. |
| 5 | **Probably wrong auth header.** OpenAI-style APIs expect `Authorization: Bearer <key>`, not the bare key. | `headers={"Authorization": f"Bearer {KEY}"}` |
| 6 | **A new connection per message.** Each call opens a new TCP/TLS connection, which is slow. | Create one `AsyncClient` when the bot starts and reuse it. |

## The fixed version

[`solution.py`](solution.py) is the same function with these fixes: `httpx.AsyncClient`, a timeout,
a status check, safe parsing, a `Bearer` header and a shared client. When anything fails, the user gets
"Sorry, please try again later." instead of the bot crashing. A retry for 429 and 5xx would wrap the
`post` call in a small loop; it is left out to keep the answer short.
