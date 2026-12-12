# Liza Studio interview — answers

My answers to Liza Studio's interview questions, written in Python (with FastAPI where a question
needs an API). Everything is kept short and simple so it reads fast.

## Layout

```text
questions/<ID>-<slug>/   one folder per question: README.md (question + answer), solution.py, tests
ai-usage/                how I used AI (Claude Code), and for which questions
docs/adr/                the few decisions behind this repo
```

## Run

With [uv](https://github.com/astral-sh/uv):

```sh
uv run pytest
```

Or with plain pip:

```sh
python -m venv .venv && . .venv/bin/activate
pip install pytest   # plus the packages listed under `dependencies` in pyproject.toml
pytest
```

## Questions

- [B1 — Calling a model from an async Telegram bot](questions/B1-async-model-call/README.md)
