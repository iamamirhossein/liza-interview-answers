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
  - `README.md`: the question verbatim, the answer, how to run it, and time/space complexity where it
    applies;
  - `solution.py` (or `app.py` for a FastAPI answer);
  - `test_solution.py`: a few short pytest tests, one behaviour each.
- **Readable code:**
  - type hints and plain, spelled-out names;
  - small functions;
  - no clever one-liners and no abstraction "for later";
  - comments only to explain *why*;
  - a solution file should take about two minutes to read.
- **Tooling:** one root `pyproject.toml` managed with [uv](https://github.com/astral-sh/uv), and
  [pytest](https://github.com/pytest-dev/pytest) for tests. There is no formatter for now.

## Consequences

- One command runs every answer's tests: `uv run pytest`.
- Answers that need FastAPI or another package add it to `pyproject.toml` when they need it.
- The use of AI is recorded honestly per question and summarised in `ai-usage/`.
