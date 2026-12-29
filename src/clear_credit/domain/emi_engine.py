from decimal import Decimal


def calculate_emi(amount: Decimal, annual_rate: Decimal, months: int) -> Decimal:
    monthly_rate = annual_rate / Decimal("1200")
    growth = (1 + monthly_rate) ** months
    emi = amount * monthly_rate * growth / (growth - 1)
    return emi.quantize(Decimal("0.01"))