from pathlib import Path
from typing import TypeVar

from google import genai
from google.genai import types
from pydantic import BaseModel

from clear_credit.config import settings
from clear_credit.prompts import extraction_prompts as prompts
from clear_credit.schemas.loan_models import BankStatement, SalarySlip

Model = TypeVar("Model", bound=BaseModel)


def _extract(client: genai.Client, path: Path, prompt: str, model: type[Model]) -> Model:
    document = types.Part.from_bytes(data=path.read_bytes(), mime_type="application/pdf")
    response = client.models.generate_content(
        model=settings.GEMINI_MODEL,
        contents=[document, prompt],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_json_schema=model.model_json_schema(),
        ),
    )
    return model.model_validate_json(response.text)


def read_salary_slip(client: genai.Client, path: Path) -> SalarySlip:
    return _extract(client, path, prompts.SALARY_SLIP_PROMPT, SalarySlip)


def read_bank_statement(client: genai.Client, path: Path) -> BankStatement:
    return _extract(client, path, prompts.BANK_STATEMENT_PROMPT, BankStatement)