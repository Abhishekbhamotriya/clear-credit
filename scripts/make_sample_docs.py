"""Creates fake salary slips and bank statements. No real data."""

from pathlib import Path

from fpdf import FPDF

DATA_DIR = Path("src/clear_credit/data")


def write_pdf(path: Path, title: str, lines: list[str]) -> None:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 12, title, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=12)
    for line in lines:
        pdf.cell(0, 8, line, new_x="LMARGIN", new_y="NEXT")
    pdf.output(str(path))


def make_applicant(folder: str, name: str, net_salary: int, bank_salary: int, emi: int) -> None:
    target = DATA_DIR / folder
    target.mkdir(parents=True, exist_ok=True)

    write_pdf(
        target / "salary_slip.pdf",
        "Demo Company Pvt Ltd - Salary Slip",
        [
            f"Employee Name: {name}",
            "Month: November 2026",
            f"Gross Salary: {net_salary + 8000}",
            "Deductions: 8000",
            f"Net Salary: {net_salary}",
            "SAMPLE DOCUMENT - FAKE DATA",
        ],
    )

    write_pdf(
        target / "bank_statement.pdf",
        "Demo Bank - Account Statement",
        [
            f"Account Holder: {name}",
            f"01-Sep-2026  SALARY CREDIT  {bank_salary}",
            f"05-Sep-2026  LOAN EMI DEBIT  {emi}",
            f"01-Oct-2026  SALARY CREDIT  {bank_salary}",
            f"05-Oct-2026  LOAN EMI DEBIT  {emi}",
            f"01-Nov-2026  SALARY CREDIT  {bank_salary}",
            f"05-Nov-2026  LOAN EMI DEBIT  {emi}",
            "SAMPLE DOCUMENT - FAKE DATA",
        ],
    )


if __name__ == "__main__":
    make_applicant("ravi", "Ravi Kumar", net_salary=60000, bank_salary=60000, emi=5000)
    make_applicant("amit", "Amit Sharma", net_salary=80000, bank_salary=50000, emi=4000)
    print("Sample documents created")