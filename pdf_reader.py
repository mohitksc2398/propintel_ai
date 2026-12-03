
import os
import io
import re

import pymupdf
import pytesseract
from PIL import Image


# ==========================================
# 1. CONFIGURATION
# ==========================================

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "extracted_text"

TESSERACT_PATH = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# Configure Tesseract
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

# OCR settings
OCR_SCALE = 3
OCR_CONFIG = "--oem 3 --psm 11"

# Pages with fewer characters than this use OCR
MIN_TEXT_LENGTH = 30

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


# ==========================================
# 2. TEXT EXTRACTION
# ==========================================

def extract_page_text(page):
    """
    Extract selectable text from a PDF page.
    """

    return page.get_text("text").strip()


# ==========================================
# 3. OCR EXTRACTION
# ==========================================

def extract_page_ocr(page):
    """
    Convert a PDF page into an image
    and extract text using Tesseract OCR.
    """

    pix = page.get_pixmap(
        matrix=pymupdf.Matrix(OCR_SCALE, OCR_SCALE),
        alpha=False
    )

    image_bytes = pix.tobytes("png")

    image = Image.open(
        io.BytesIO(image_bytes)
    )

    text = pytesseract.image_to_string(
        image,
        config=OCR_CONFIG
    )

    return text.strip()


# ==========================================
# 4. PROCESS INDIVIDUAL PDF
# ==========================================

def process_pdf(pdf_path):
    """
    Process one PDF:
    - Extract selectable text where available.
    - Use OCR for scanned pages.
    - Preserve page numbers.
    - Save extracted text to a TXT file.

    Returns the output TXT file path.
    """

    if not os.path.exists(pdf_path):
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}"
        )

    if not pdf_path.lower().endswith(".pdf"):
        raise ValueError("Only PDF files are supported.")

    if not os.path.isfile(TESSERACT_PATH):
        raise FileNotFoundError(
            f"Tesseract not found at: {TESSERACT_PATH}"
        )

    document = pymupdf.open(pdf_path)

    pdf_name = os.path.splitext(
        os.path.basename(pdf_path)
    )[0]

    output_path = os.path.join(
        OUTPUT_FOLDER,
        pdf_name + ".txt"
    )

    extracted_content = []

    text_pages = 0
    ocr_pages = 0
    failed_pages = 0

    total_pages = len(document)

    print("\n===================================")
    print("PDF PROCESSING STARTED")
    print("File:", os.path.basename(pdf_path))
    print("Total pages:", total_pages)
    print("===================================")

    try:

        for page_index, page in enumerate(document):

            page_number = page_index + 1

            print(
                f"\nProcessing page {page_number}/{total_pages}..."
            )

            try:

                # First attempt: selectable text
                text = extract_page_text(page)

                if len(text) >= MIN_TEXT_LENGTH:

                    status = "TEXT EXTRACTED"
                    text_pages += 1

                else:

                    # Second attempt: OCR
                    print("Selectable text insufficient. Running OCR...")

                    text = extract_page_ocr(page)

                    if text:
                        status = "OCR EXTRACTED"
                        ocr_pages += 1
                    else:
                        status = "NO TEXT FOUND"
                        failed_pages += 1

                print("Status:", status)

            except Exception as page_error:

                print(
                    f"Page {page_number} failed: {page_error}"
                )

                text = ""
                status = "PROCESSING FAILED"
                failed_pages += 1

            # Preserve page number and extraction method
            page_content = (
                f"\n--- PAGE {page_number} ---\n"
                f"--- STATUS: {status} ---\n"
                f"{text}\n"
            )

            extracted_content.append(page_content)

    finally:
        document.close()

    # ======================================
    # 5. SAVE EXTRACTED TEXT
    # ======================================

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as output_file:

        output_file.write(
            "\n".join(extracted_content)
        )

    # ======================================
    # 6. PROCESSING SUMMARY
    # ======================================

    print("\n===================================")
    print("PDF PROCESSING COMPLETED")
    print("===================================")

    print("Total pages:", total_pages)
    print("Text-based pages:", text_pages)
    print("OCR-based pages:", ocr_pages)
    print("Failed/empty pages:", failed_pages)

    print("\nExtracted text saved at:")
    print(output_path)

    print("===================================")

    return output_path


# ==========================================
# 7. PROCESS ALL PDFs (STANDALONE MODE)
# ==========================================

if __name__ == "__main__":

    pdf_files = [
        filename
        for filename in os.listdir(UPLOAD_FOLDER)
        if filename.lower().endswith(".pdf")
    ]

    if not pdf_files:
        print("No PDF files found in uploads folder.")

    else:

        for filename in pdf_files:

            pdf_path = os.path.join(
                UPLOAD_FOLDER,
                filename
            )

            try:
                process_pdf(pdf_path)

            except Exception as error:
                print(
                    f"\nFailed to process {filename}: {error}"
                )
