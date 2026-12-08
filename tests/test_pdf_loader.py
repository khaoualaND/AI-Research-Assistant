
from src.ingestion.pdf_loader import extract_text_from_pdf


pdf_path = "data/raw/introduction_to_ai.pdf"

text = extract_text_from_pdf(pdf_path)

print("PDF extraction successful!")
print("Extracted characters:", len(text))
print("\nFirst 1000 characters:\n")
print(text[:1000])
