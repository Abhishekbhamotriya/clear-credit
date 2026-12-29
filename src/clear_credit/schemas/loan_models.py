from decimal import Decimal
from enum import StrEnum
from typing import Annotated

from pydantic import BaseModel, Field, WithJsonSchema

Money = Annotated[Decimal, WithJsonSchema({"type": "number"})]


class DecisionStatus(StrEnum):
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    MANUAL_REVIEW = "MANUAL_REVIEW"


class SalarySlip(BaseModel):
    employee_name: str
    net_monthly_salary: Money = Field(gt=0)


class BankStatement(BaseModel):
    account_holder: str
    avg_salary_credit: Money = Field(ge=0)
    existing_emi: Money = Field(ge=0)


class LoanRequest(BaseModel):
    amount: Decimal = Field(gt=0)
    tenure_months: int = Field(ge=6, le=60)


class LoanApplication(BaseModel):
    applicant_name: str
    age: int
    employment_months: int = Field(ge=0)
    request: LoanRequest
    salary_slip: SalarySlip
    bank_statement: BankStatement


class Decision(BaseModel):
    status: DecisionStatus
    reasons: list[str]