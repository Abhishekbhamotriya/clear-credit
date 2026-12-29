from clear_credit.callbacks.safety import mask_pii


def test_personal_numbers_are_masked():
    text = "PAN ABCDE1234F, Aadhaar 1234 5678 9012, phone 9876543210"
    assert mask_pii(text) == "PAN [PAN], Aadhaar [AADHAAR], phone [PHONE]"


def test_loan_amounts_are_not_masked():
    assert mask_pii("Loan 300000, salary 60000") == "Loan 300000, salary 60000"