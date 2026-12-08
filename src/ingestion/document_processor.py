
from pathlib import Path

from src.ingestion.pdf_loader import extract_text_from_pdf
from src.preprocessing.text_cleaner import clean_text
from src.preprocessing.chunker import split_text_into_chunks


def process_pdf(
    file_path: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[dict]:
    """
    Extract, clean, and chunk a PDF document.

    Returns a list of chunks with their source metadata.
    """

    # Step 1: Extract text
    raw_text = extract_text_from_pdf(file_path)

    # Step 2: Clean extracted text
    cleaned_text = clean_text(raw_text)

    # Step 3: Split text into chunks
    chunks = split_text_into_chunks(
        cleaned_text,
        chunk_size=chunk_size,
        overlap=overlap
    )

    # Step 4: Attach metadata to each chunk
    documents = []

    for index, chunk in enumerate(chunks):
        documents.append({
            "text": chunk,
            "metadata": {
                "source": Path(file_path).name,
                "chunk_index": index
            }
        })

    return documents
