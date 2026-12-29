from decimal import Decimal

from clear_credit.domain.eligibility_rules import decide
from clear_credit.domain.emi_engine import calculate_emi
from clear_credit.schemas.loan_models import (
    BankStatement,
    DecisionStatus,
    LoanApplication,
    LoanRequest,
    SalarySlip,
)


def make_application(salary=60000, bank=60000, existing_emi=5000, amount=300000):
    return LoanApplication(
        applicant_name="Ravi Kumar",
        age=30,
        employment_months=36,
        request=LoanRequest(amount=amount, tenure_months=24),
        salary_slip=SalarySlip(employee_name="Ravi Kumar", net_monthly_salary=salary),
        bank_statement=BankStatement(
            account_holder="Ravi Kumar", avg_salary_credit=bank, existing_emi=existing_emi
        ),
    )


def test_emi_calculation():
    assert calculate_emi(Decimal("100000"), Decimal("12"), 12) == Decimal("8884.88")


def test_good_application_is_approved():
    assert decide(make_application()).status == DecisionStatus.APPROVED


def test_low_salary_is_rejected():
    result = decide(make_application(salary=20000, bank=20000, amount=100000))
    assert result.status == DecisionStatus.REJECTED
    assert len(result.reasons) == 1


def test_high_existing_emi_is_rejected():
    assert decide(make_application(existing_emi=30000)).status == DecisionStatus.REJECTED


def test_salary_mismatch_goes_to_manual_review():
    result = decide(make_application(salary=80000, bank=50000))
    assert result.status == DecisionStatus.MANUAL_REVIEW