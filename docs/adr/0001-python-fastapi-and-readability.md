# ADR 0001: Python, FastAPI only when needed, readability first

Status: accepted · 2026-12-12

## Context

These are answers to Liza Studio's interview questions. The interviewer has to read every answer
quickly, so how easy the code is to read matters more than how clever it is.

## Decision

- **Python 3.12+.** Use the standard library first, and add a package only when it clearly makes the
  answer shorter or clearer.
- **FastAPI** only when a question needs an HTTP API. Otherwise, no framework.
- **One folder per question:** `questions/<ID>-<slug>/`, using Liza's question ID (for example
  `questions/B1-async-model-call/`). Each folder has:
  - `README.md`: the question verbatim and the answer;
  - when code helps, a short `solution.py` (or `app.py` for a FastAPI answer).
- **Keep it short.**
  - The code is a short, direct fix, not a complete production version.
  - No unit tests and no time/space complexity sections.
- **Readable code:**
  - type hints and plain, spelled-out names;
  - small functions;
  - no clever one-liners and no abstraction "for later";
  - comments only to explain *why*.
- **Tooling:** one root `pyproject.toml` managed with [uv](https://github.com/astral-sh/uv). It is not
  an installable package. There is no formatter.

## Consequences

- An answer that needs FastAPI or another package adds it to `pyproject.toml` when it needs it.
- The use of AI is recorded honestly per question and summarised in `ai-usage/`.
