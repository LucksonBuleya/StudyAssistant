import pymupdf
import re

def extract_text_from_pdf(file_path):
    """
    Extracts text from a PDF while preserving page numbers.
    """
    document = pymupdf.open(file_path)

    pages = []

    for page_number, page in enumerate(document, start=1):
        page_text = page.get_text()
        page_text = re.sub(r'\s+', ' ', page_text).strip()          #Replaces repeated whitespace and line breaks

        pages.append({
            "page_number": page_number,
            "text": page_text
        })

    document.close()
    return pages

    