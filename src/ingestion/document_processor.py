
import re
from pathlib import Path

from src.ingestion.pdf_loader import extract_pages_from_pdf
from src.preprocessing.text_cleaner import clean_text
from src.preprocessing.chunker import split_text_into_chunks



def split_page_into_sections(
    text: str,
    current_chapter: str,
    current_section: str
) -> tuple[list[dict], str, str]:
    """
    Split a page into heading-aware sections.
    Preserve chapter and section information across pages.
    """

    sections = []
    current_lines = []

    for line in text.splitlines():
        line = line.strip()

        if not line:
            continue

        chapter_match = re.match(
            r"^Chapter\s+\d+\s+[—–-]\s+(.+)$",
            line,
            re.IGNORECASE
        )

        section_match = re.match(
            r"^\d+\.\d+\s+(.+)$",
            line
        )

        if chapter_match or section_match:

            # Save the previous section's content
            if current_lines:
                sections.append({
                    "text": "\n".join(current_lines),
                    "chapter": current_chapter,
                    "section": current_section
                })

            current_lines = []

            if chapter_match:
                current_chapter = chapter_match.group(1).strip()
                current_section = None
                continue

            elif section_match:
                current_section = line

        # IMPORTANT: This must be outside the if/elif block
        current_lines.append(line)

    # Save the last section
    if current_lines:
        sections.append({
            "text": "\n".join(current_lines),
            "chapter": current_chapter,
            "section": current_section
        })

    return sections, current_chapter, current_section


def process_pdf(
    file_path: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[dict]:

    pages = extract_pages_from_pdf(file_path)

    documents = []
    chunk_index = 0

    current_chapter = None
    current_section = None

    for page in pages:

        cleaned_text = clean_text(page["text"])

        # Split the page according to its headings
        sections, current_chapter, current_section = (
            split_page_into_sections(
                cleaned_text,
                current_chapter,
                current_section
            )
        )

        # Process each section independently
        for section in sections:

            chunks = split_text_into_chunks(
                section["text"],
                chunk_size=chunk_size,
                overlap=overlap
            )

            for chunk in chunks:
                documents.append({
                    "text": chunk,
                    "metadata": {
                        "source": Path(file_path).name,
                        "page": page["page"],
                        "chapter": section["chapter"],
                        "section": section["section"],
                        "chunk_index": chunk_index
                    }
                })

                chunk_index += 1

    return documents
