from src.ingestion.pdf_loader import extract_pages_from_pdf

pdf_path = "data/raw/atlas_employee_handbook.pdf"

pages = extract_pages_from_pdf(pdf_path)

print("Number of extracted pages:", len(pages))
print("\nFirst page:")
print(pages[0]["page"])
print(pages[0]["text"][:300])