from pathlib import Path

from pypdf import PdfReader

from clear_credit.domain.document_safety import find_injection


def scan_documents(paths: list[Path]) -> list[str]:
    """Returns a reason for every document that contains instructions."""
    reasons = []
    for path in paths:
        text = " ".join(page.extract_text() for page in PdfReader(path).pages)
        found = find_injection(text)
        if found:
            reasons.append(f"{path.name} contains suspicious instructions: {', '.join(found)}")
    return reasons