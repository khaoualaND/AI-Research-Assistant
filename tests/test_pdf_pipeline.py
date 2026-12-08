
from src.ingestion.pdf_loader import extract_text_from_pdf
from src.preprocessing.text_cleaner import clean_text


pdf_path = "data/raw/introduction_to_ai.pdf"

# Step 1: Extract text from the PDF
raw_text = extract_text_from_pdf(pdf_path)

# Step 2: Clean the extracted text
cleaned_text = clean_text(raw_text)

# Step 3: Check the result
print("PDF pipeline successful!")
print("Raw characters:", len(raw_text))
print("Cleaned characters:", len(cleaned_text))

print("\nCleaned text preview:\n")
print(cleaned_text[:1000])

assert len(cleaned_text) > 0

print("\nPipeline test passed!")
