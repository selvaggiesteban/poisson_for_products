"""PDF report generator placeholder."""

from typing import Dict
from pathlib import Path


def generate_pdf_report(data: Dict, output_path: str) -> str:
    path = Path(output_path) / "report.pdf"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("PDF generation requires reportlab or weasyprint.\n")
    return str(path)
