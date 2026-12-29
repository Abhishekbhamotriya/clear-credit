from clear_credit.config import policy_rules as policy
from clear_credit.domain.emi_engine import calculate_emi
from clear_credit.schemas.loan_models import Decision, DecisionStatus, LoanApplication


def find_mismatches(app: LoanApplication) -> list[str]:
    issues = []
    name = app.applicant_name.strip().casefold()
    slip_name = app.salary_slip.employee_name.strip().casefold()
    bank_name = app.bank_statement.account_holder.strip().casefold()
    if name != slip_name or name != bank_name:
        issues.append("Applicant name does not match the documents")

    slip = app.salary_slip.net_monthly_salary
    bank = app.bank_statement.avg_salary_credit
    if abs(slip - bank) / slip > policy.SALARY_MISMATCH_TOLERANCE:
        issues.append(f"Salary slip ({slip}) and bank credit ({bank}) do not match")
    return issues


def find_violations(app: LoanApplication) -> list[str]:
    failures = []
    salary = app.salary_slip.net_monthly_salary

    if not policy.MIN_AGE <= app.age <= policy.MAX_AGE:
        failures.append(f"Age must be {policy.MIN_AGE} to {policy.MAX_AGE}")
    if app.employment_months < policy.MIN_EMPLOYMENT_MONTHS:
        failures.append(f"Employment must be at least {policy.MIN_EMPLOYMENT_MONTHS} months")
    if salary < policy.MIN_NET_SALARY:
        failures.append(f"Net salary must be at least {policy.MIN_NET_SALARY}")
    if app.request.amount > salary * policy.MAX_SALARY_MULTIPLE:
        failures.append(f"Loan cannot exceed {policy.MAX_SALARY_MULTIPLE} times salary")

    new_emi = calculate_emi(
        app.request.amount, policy.ANNUAL_INTEREST_RATE, app.request.tenure_months
    )
    total_emi = app.bank_statement.existing_emi + new_emi
    if total_emi / salary > policy.MAX_EMI_TO_INCOME:
        failures.append(f"Total EMI ({total_emi}) is above the allowed share of salary")
    return failures


def decide(app: LoanApplication) -> Decision:
    mismatches = find_mismatches(app)
    if mismatches:
        return Decision(status=DecisionStatus.MANUAL_REVIEW, reasons=mismatches)

    violations = find_violations(app)
    if violations:
        return Decision(status=DecisionStatus.REJECTED, reasons=violations)

    return Decision(status=DecisionStatus.APPROVED, reasons=["All policy checks passed"])