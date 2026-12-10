
from src.ingestion.document_processor import process_pdf
from src.retrieval.chroma_store import store_chunks


def index_pdf(file_path: str):
    """
    Process a PDF and index its chunks in ChromaDB.
    """

    print("Processing PDF...")

    documents = process_pdf(file_path)

    print(f"Generated {len(documents)} chunks.")
    print("Generating embeddings and storing chunks...")

    store_chunks(documents)

    print("PDF indexing completed successfully!")


if __name__ == "__main__":
    pdf_path = "data/raw/atlas_employee_handbook.pdf"
    index_pdf(pdf_path)
