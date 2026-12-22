
from app.document_loader import extract_text_from_pdf
from app.chunking import chunk_document

pdf_path = "documents/MyEAS.pdf"

# Extract text from the PDF
pages = extract_text_from_pdf(pdf_path)

print(f"Pages extracted: {len(pages)}")

# Divide the extracted text into chunks
chunks = chunk_document(pages)

print(f"Total chunks created: {len(chunks)}")

# Display the first chunk for verification
if chunks:
    print("\nFirst Chunk:")
    print(f"chunk number: {chunks[0]['chunk_number']}")
    print(f"Page number: {chunks[0]['page_number']}")
    print(chunks[0]["text"])