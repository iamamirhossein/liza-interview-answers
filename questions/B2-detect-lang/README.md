# B2 — Detect the language of a text

## Question (verbatim)

Write a function detect_lang(text) returning "hy", "ru", "en" or "mixed" (up to 15 lines, Python).

## My answer

```python
import re

def detect_lang(text):
    counts = {
        "hy": len(re.findall(r"[Ա-֏]", text)),
        "ru": len(re.findall(r"[Ѐ-ӿ]", text)),
        "en": len(re.findall(r"[a-zA-Z]", text)),
    }
    total = sum(counts.values())
    if total == 0:
        return "mixed"
    lang = max(counts, key=counts.get)
    return lang if counts[lang] / total >= 0.8 else "mixed"
```

It counts the letters of each script, takes the largest, and returns "mixed" when no script reaches 80 %.

## Suggestions (from AI: Claude Code)

1. **Count Armenian letters only.** `Ա-֏` is the whole Armenian block, so it also counts
   punctuation and symbols: `"֏ 500"` (the dram sign) returns "hy". `[Ա-Ֆա-և]`
   counts only the capital letters, the small letters and `և`.
2. **Type hints:** `def detect_lang(text: str) -> str:`.
3. **Threshold and empty input.** 0.8 is a choice: `"Ես սիրում եմ Python"` is 67 % Armenian, so it
   returns "mixed", while 0.6 would return "hy". Text with no letters returns "mixed", because the
   question allows only four outputs.

## The fixed version

[`solution.py`](solution.py) is my answer with suggestions 1 and 2 applied. It is 14 lines, within the limit of 15.
