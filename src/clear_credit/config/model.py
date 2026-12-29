"""One place for model and retry settings."""

from google.adk.models import Gemini
from google.genai import types

from clear_credit.config import settings

RETRY = types.HttpRetryOptions(
    attempts=5,
    initial_delay=2,
    max_delay=20,
    http_status_codes=[429, 500, 503],
)

AGENT_MODEL = Gemini(model=settings.GEMINI_MODEL, retry_options=RETRY)
CLIENT_OPTIONS = types.HttpOptions(retry_options=RETRY, timeout=60_000)  # milliseconds