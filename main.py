
from app.document_loader import extract_text_from_pdf

pdf_path = "documents/MyEAS.pdf"

text = extract_text_from_pdf(pdf_path)

print(text)
