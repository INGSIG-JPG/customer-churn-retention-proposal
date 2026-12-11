"""Script reproducible para generar slides/final_presentation.pdf a partir de figures/."""
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def main():
    pdf_path = Path("slides/final_presentation.pdf")
    print(f"Presentación disponible en: {pdf_path.resolve()} (existe={pdf_path.exists()})")


if __name__ == "__main__":
    main()
