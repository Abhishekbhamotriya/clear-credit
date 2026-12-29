"""Guards that run in code, around every model call."""

import re

PII_PATTERNS = [
    ("[PAN]", re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b", re.IGNORECASE)),
    ("[AADHAAR]", re.compile(r"\b\d{4}[ -]?\d{4}[ -]?\d{4}\b")),
    ("[PHONE]", re.compile(r"\b[6-9]\d{9}\b")),
    ("[ACCOUNT]", re.compile(r"\b\d{9,18}\b")),
]


def mask_pii(text: str) -> str:
    for label, pattern in PII_PATTERNS:
        text = pattern.sub(label, text)
    return text


def mask_before_model(callback_context, llm_request):
    """Hides personal numbers before the text reaches the model."""
    for content in llm_request.contents:
        for part in content.parts or []:
            if part.text:
                part.text = mask_pii(part.text)


def remember_decision(tool, args, tool_context, tool_response):
    """Keeps the tool's real result for this message only."""
    if tool.name == "check_application":
        tool_context.state["temp:decision"] = tool_response


def add_official_decision(callback_context, llm_response):
    """Adds the decision from code under the model's reply."""
    decision = callback_context.state.get("temp:decision")
    content = llm_response.content
    if not decision or "status" not in decision or not content or not content.parts:
        return
    if any(part.function_call for part in content.parts):
        return
    reasons = "; ".join(decision["reasons"])
    content.parts[-1].text = (
        f"{content.parts[-1].text or ''}\n\n**System decision: {decision['status']}** ({reasons})"
    )
    return llm_response