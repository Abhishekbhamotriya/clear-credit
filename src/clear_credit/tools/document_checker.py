from clear_credit.config import policy_rules as policy
from clear_credit.tools.loan_tools import DATA_DIR, list_applicants


def check_documents(applicant_id: str) -> dict:
    """Checks which required documents an applicant has not submitted.

    Args:
        applicant_id: an id returned by list_applicants, for example "neha".

    Returns:
        The applicant's missing documents, or an error message.
    """
    if applicant_id not in list_applicants():
        return {"error": f"No application found for '{applicant_id}'"}

    folder = DATA_DIR / applicant_id
    missing = [name for name in policy.REQUIRED_DOCUMENTS if not (folder / name).exists()]
    return {"applicant_id": applicant_id, "missing_documents": missing}