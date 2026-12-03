
import re


def split_into_chunks(
    extracted_text,
    source_document,
    chunk_size=1000,
    overlap=150
):
    """
    Split extracted PDF text into smaller chunks.
    Preserve document name and source page.
    """

    if not extracted_text or not extracted_text.strip():
        return []

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk_size or overlap.")

    # Separate content by original PDF page markers
    pages = re.split(
        r"--- PAGE (\d+) ---",
        extracted_text
    )

    chunks = []

    for index in range(1, len(pages), 2):

        page_number = int(pages[index])
        page_text = pages[index + 1].strip()

        # Remove extraction status markers
        page_text = re.sub(
            r"--- STATUS:.*?---",
            "",
            page_text
        ).strip()

        if not page_text:
            continue

        start = 0

        while start < len(page_text):

            end = start + chunk_size

            # Prefer splitting at a word boundary
            if end < len(page_text):
                boundary = page_text.rfind(" ", start, end)

                if boundary > start:
                    end = boundary

            chunk_text = page_text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "metadata": {
                        "source_document": source_document,
                        "page_number": page_number
                    }
                })

            if end >= len(page_text):
                break

            start = end - overlap

    return chunks


if __name__ == "__main__":

    file_path = "extracted_text/ATS Greens Village Brochure.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    result = split_into_chunks(
        extracted_text=text,
        source_document="ATS Greens Village Brochure.pdf"
    )

    print("Total chunks:", len(result))

    for chunk in result[:3]:
        print("\n--------------------")
        print("Metadata:", chunk["metadata"])
        print("Text:", chunk["text"][:300])
