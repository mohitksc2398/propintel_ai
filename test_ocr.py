
import os
import pymupdf
import pytesseract
from PIL import Image
import io

# Tesseract installation location
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "extracted_text"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def process_pdf(pdf_path):

    document = pymupdf.open(pdf_path)

    pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
    output_path = os.path.join(OUTPUT_FOLDER, pdf_name + ".txt")

    print("\n================================")
    print("Processing:", pdf_name)
    print("Total pages:", len(document))
    print("================================")

    extracted_content = []

    for page_number, page in enumerate(document, start=1):

        # First, try normal PDF text extraction
        text = page.get_text("text").strip()

        if len(text) > 30:
            status = "TEXT EXTRACTED"

        else:
            status = "OCR PROCESSING"

            # Convert PDF page into a high-resolution image
            pix = page.get_pixmap(
                matrix=pymupdf.Matrix(4, 4),
                alpha=False
            )

            image = Image.open(
                io.BytesIO(pix.tobytes("png"))
            )

            # Convert image to OCR text
            text = pytesseract.image_to_string(
                image,
                config="--oem 3 --psm 11"
            ).strip()

        print(f"Page {page_number}: {status}")

        extracted_content.append(
            f"\n--- PAGE {page_number} ---\n{text}\n"
        )

    # Save all extracted pages
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("\n".join(extracted_content))

    document.close()

    print("\nSaved:", output_path)


# Process every PDF in uploads folder
for filename in os.listdir(UPLOAD_FOLDER):

    if filename.lower().endswith(".pdf"):

        pdf_path = os.path.join(UPLOAD_FOLDER, filename)

        process_pdf(pdf_path)
