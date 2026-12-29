"""Dummy lending policy. Change limits here, not in the logic."""

from decimal import Decimal

MIN_AGE = 21
MAX_AGE = 60
MIN_EMPLOYMENT_MONTHS = 12
MIN_NET_SALARY = Decimal("25000")
ANNUAL_INTEREST_RATE = Decimal("12")
MAX_EMI_TO_INCOME = Decimal("0.50")
MAX_SALARY_MULTIPLE = 20
SALARY_MISMATCH_TOLERANCE = Decimal("0.10")