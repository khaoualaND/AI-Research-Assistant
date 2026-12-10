
from src.ingestion.document_processor import process_pdf

pdf_path = "data/raw/atlas_employee_handbook.pdf"

documents = process_pdf(
    pdf_path,
    chunk_size=500,
    overlap=100
)

print("Document processing successful!")
print("Total chunks:", len(documents))

print("\nFirst chunk metadata:")
print(documents[0]["metadata"])

print("\nFirst chunk text:")
print(documents[0]["text"])

print("\nFirst five chunk lengths:")
for document in documents[:5]:
    print(len(document["text"]))

# Basic validation
assert len(documents) > 0
assert "text" in documents[0]
assert "metadata" in documents[0]

# Validate metadata
assert documents[0]["metadata"]["source"] == "atlas_employee_handbook.pdf"
assert "page" in documents[0]["metadata"]

# Validate page numbers
assert all(
    1 <= document["metadata"]["page"] <= 59
    for document in documents
)

print("\n--- Sample chunks ---")

print("\n--- First 15 pages: beginning of each page ---")

seen_pages = set()

for document in documents:
    page = document["metadata"]["page"]

    if page not in seen_pages:
        seen_pages.add(page)
        print(f"\n--- PAGE {page} ---")
        print(document["text"][:350])

    if len(seen_pages) == 15:
        break

print("\n--- Page 11 metadata ---")

for document in documents:
    if document["metadata"]["page"] == 11:
        print(document["metadata"])
