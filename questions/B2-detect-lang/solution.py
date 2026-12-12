import re


def detect_lang(text: str) -> str:
    counts = {
        "hy": len(re.findall(r"[Ա-Ֆա-և]", text)),  # Armenian letters only
        "ru": len(re.findall(r"[Ѐ-ӿ]", text)),
        "en": len(re.findall(r"[a-zA-Z]", text)),
    }
    total = sum(counts.values())
    if total == 0:
        return "mixed"
    lang = max(counts, key=counts.get)
    return lang if counts[lang] / total >= 0.8 else "mixed"
