"""Reads one applicant's documents and prints the decision."""

import sys
from pathlib import Path

from google import genai

from clear_credit.config import settings
from clear_credit.domain.eligibility_rules import decide
from clear_credit.schemas.loan_models import LoanApplication, LoanRequest
from clear_credit.tools.document_reader import read_bank_statement, read_salary_slip

APPLICANTS = {"ravi": "Ravi Kumar", "amit": "Amit Sharma"}


def main(folder: str) -> None:
    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    docs = Path("src/clear_credit/data") / folder

    slip = read_salary_slip(client, docs / "salary_slip.pdf")
    bank = read_bank_statement(client, docs / "bank_statement.pdf")
    print("Salary slip:", slip)
    print("Bank statement:", bank)

    application = LoanApplication(
        applicant_name=APPLICANTS[folder],
        age=30,
        employment_months=36,
        request=LoanRequest(amount=300000, tenure_months=24),
        salary_slip=slip,
        bank_statement=bank,
    )
    result = decide(application)
    print("Decision:", result.status)
    for reason in result.reasons:
        print(" -", reason)


if __name__ == "__main__":
    main(sys.argv[1])