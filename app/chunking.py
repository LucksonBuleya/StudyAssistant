def chunk_document(pages, chunk_size=500, overlap=100):
    """
    Divides extracted PDF pages into smaller chunks.
    Preserves the original page numbers for reference.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be non-negative and less than chunk size.")

    chunks = []

    for page in pages:
        text = page["text"]
        page_number = page["page_number"]

        start = 0
        chunk_number = 1

        while start < len(text):
            end = start + chunk_size

            chunk_text = text[start:end]

            chunks.append({
                "chunk_number": chunk_number,
                "page_number": page_number,
                "text": chunk_text
            })

            chunk_number += 1
            start += chunk_size - overlap

    return chunks

