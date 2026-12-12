# Liza Studio interview — answers

My answers to Liza Studio's interview questions, written in Python (with FastAPI where a question
needs an API). Everything is kept short and simple so it reads fast.

## Layout

```text
questions/<ID>-<slug>/   one folder per question: README.md (question + answer), a short solution.py
ai-usage/                how I used AI (Claude Code), and for which questions
docs/adr/                the few decisions behind this repo
```

## Setup

With [uv](https://github.com/astral-sh/uv):

```sh
uv sync
```

Or with plain pip:

```sh
python -m venv .venv && . .venv/bin/activate
pip install httpx   # the packages listed under `dependencies` in pyproject.toml
```

## Questions

- [B1 — Calling a model from an async Telegram bot](questions/B1-async-model-call/README.md)
- [B2 — Detect the language of a text](questions/B2-detect-lang/README.md)
- [B3 — A system prompt that answers in the user's language](questions/B3-system-prompt/README.md)
- [C1 — Translate into Armenian](questions/C1-translate-to-armenian/README.md)
- [C2 — Translate into Armenian](questions/C2-translate-to-armenian/README.md)
- [C3 — Answer in Armenian](questions/C3-answer-in-armenian/README.md)

## AI usage

How I used Claude Code, and what in each answer is mine and what came from the AI:
[ai-usage/README.md](ai-usage/README.md).
