"""Tools the agent can call. The agent passes only an applicant id, never numbers."""

import json
from pathlib import Path

from google import genai

from clear_credit.config import settings
from clear_credit.config.model import CLIENT_OPTIONS
from clear_credit.domain.eligibility_rules import decide
from clear_credit.schemas.loan_models import Decision, DecisionStatus, LoanApplication
from clear_credit.tools.document_reader import read_bank_statement, read_salary_slip
from clear_credit.tools.document_scanner import scan_documents

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def list_applicants() -> list[str]:
    """Returns the ids of applicants who have submitted an application."""
    return sorted(path.parent.name for path in DATA_DIR.glob("*/application.json"))


def check_application(applicant_id: str) -> dict:
    """Reads an applicant's documents and applies the loan policy.

    Args:
        applicant_id: an id returned by list_applicants, for example "ravi".

    Returns:
        The decision status and reasons, or an error message.
    """
    if applicant_id not in list_applicants():
        return {"error": f"No application found for '{applicant_id}'"}

    folder = DATA_DIR / applicant_id
    try:
        # Checked by code first. A suspicious document is never sent to the AI.
        warnings = scan_documents(sorted(folder.glob("*.pdf")))
        if warnings:
            decision = Decision(status=DecisionStatus.MANUAL_REVIEW, reasons=warnings)
            return decision.model_dump(mode="json")

        client = genai.Client(api_key=settings.GEMINI_API_KEY, http_options=CLIENT_OPTIONS)
        form = json.loads((folder / "application.json").read_text(encoding="utf-8"))
        application = LoanApplication(
            **form,
            salary_slip=read_salary_slip(client, folder / "salary_slip.pdf"),
            bank_statement=read_bank_statement(client, folder / "bank_statement.pdf"),
        )
    except Exception as error:
        return {"error": f"Could not process the documents: {error}"}

    return decide(application).model_dump(mode="json")