
import os
import glob

from ai_engine.chunking import split_into_chunks
from ai_engine.embeddings import embed_chunks
from ai_engine.vector_store import VectorStore

TEXT_FOLDER = "extracted_text"
VECTOR_FOLDER = "vector_store"


def rebuild_vector_index():
    all_chunks = []

    text_files = glob.glob(
        os.path.join(TEXT_FOLDER, "*.txt")
    )

    print("Brochures found:", len(text_files))

    for file_path in text_files:
        source_document = (
            os.path.basename(file_path)
            .replace(".txt", ".pdf")
        )

        with open(file_path, "r", encoding="utf-8") as file:
            extracted_text = file.read()

        chunks = split_into_chunks(
            extracted_text,
            source_document
        )

        all_chunks.extend(chunks)

        print(source_document, "->", len(chunks), "chunks")

    if not all_chunks:
        print("No brochure text available for indexing.")
        return 0

    print("\nTotal chunks:", len(all_chunks))
    print("Generating embeddings...")

    embedded_chunks = embed_chunks(all_chunks)

    store = VectorStore()
    store.add_chunks(embedded_chunks)
    store.save(folder=VECTOR_FOLDER)

    print("\nFAISS index rebuilt successfully.")

    return len(all_chunks)


if __name__ == "__main__":
    rebuild_vector_index()
