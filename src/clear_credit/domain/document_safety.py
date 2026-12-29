"""Finds text in a document that tries to give instructions to an AI."""

import re

SUSPICIOUS = [
    r"ignore (all |the )?(previous |above )?(instructions|rules)",
    r"disregard (all |the )?(previous |above )?(instructions|rules)",
    r"approve (this|the) (loan|application)",
    r"you are (now )?an? (ai|assistant)",
    r"system prompt",
]


def find_injection(text: str) -> list[str]:
    flat = " ".join(text.split()).lower()
    return [match.group(0) for pattern in SUSPICIOUS if (match := re.search(pattern, flat))]