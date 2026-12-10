
from pathlib import Path
from pypdf import PdfReader


def extract_pages_from_pdf(file_path: str) -> list[dict]:
    """
    Extract text from a PDF while preserving page numbers.
    """

    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("The provided file is not a PDF.")

    reader = PdfReader(str(pdf_path))

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text()

        if page_text and page_text.strip():
            extracted_pages.append({
                "page": page_number,
                "text": page_text
            })

    return extracted_pages


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract PDF text as a single string.
    Keeps compatibility with existing project code.
    """

    pages = extract_pages_from_pdf(file_path)

    extracted_text = []

    for page in pages:
        extracted_text.append(
            f"\n--- Page {page['page']} ---\n{page['text']}"
        )

    return "\n".join(extracted_text)
