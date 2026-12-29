import hashlib
from pathlib import Path
from typing import TypeVar

from google import genai
from google.genai import types
from pydantic import BaseModel

from clear_credit.config import settings
from clear_credit.prompts import extraction_prompts as prompts
from clear_credit.schemas.loan_models import BankStatement, SalarySlip

Model = TypeVar("Model", bound=BaseModel)

CACHE_DIR = Path(__file__).resolve().parents[3] / ".cache"


def _extract(client: genai.Client, path: Path, prompt: str, model: type[Model]) -> Model:
    data = path.read_bytes()
    # The key changes if the file, the prompt or the model changes.
    key = hashlib.sha256(data + prompt.encode() + settings.GEMINI_MODEL.encode()).hexdigest()
    cached = CACHE_DIR / f"{key}.json"
    if cached.exists():
        return model.model_validate_json(cached.read_text(encoding="utf-8"))

    response = client.models.generate_content(
        model=settings.GEMINI_MODEL,
        contents=[types.Part.from_bytes(data=data, mime_type="application/pdf"), prompt],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_json_schema=model.model_json_schema(),
        ),
    )
    result = model.model_validate_json(response.text)

    CACHE_DIR.mkdir(exist_ok=True)
    cached.write_text(result.model_dump_json(), encoding="utf-8")
    return result


def read_salary_slip(client: genai.Client, path: Path) -> SalarySlip:
    return _extract(client, path, prompts.SALARY_SLIP_PROMPT, SalarySlip)


def read_bank_statement(client: genai.Client, path: Path) -> BankStatement:
    return _extract(client, path, prompts.BANK_STATEMENT_PROMPT, BankStatement)