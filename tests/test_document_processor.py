
from src.ingestion.document_processor import process_pdf


pdf_path = "data/raw/introduction_to_ai.pdf"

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

print("\nChunk lengths:")
for document in documents[:5]:
    print(len(document["text"]))

assert len(documents) > 0
assert "text" in documents[0]
assert "metadata" in documents[0]
assert documents[0]["metadata"]["source"] == "introduction_to_ai.pdf"

print("\nDocument processing test passed!")
