
from sentence_transformers import SentenceTransformer


# Load the embedding model
MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embeddings(texts):
    """
    Convert a list of text strings into numerical vectors.
    """

    if not texts:
        return []

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings


def embed_chunks(chunks):
    """
    Generate embeddings for document chunks.
    Preserve the original chunk metadata.
    """

    if not chunks:
        return []

    texts = [chunk["text"] for chunk in chunks]

    vectors = generate_embeddings(texts)

    embedded_chunks = []

    for chunk, vector in zip(chunks, vectors):
        embedded_chunks.append({
            "text": chunk["text"],
            "metadata": chunk["metadata"],
            "embedding": vector.tolist()
        })

    return embedded_chunks


if __name__ == "__main__":

    from ai_engine.chunking import split_into_chunks

    file_path = "extracted_text/ATS Greens Village Brochure.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        extracted_text = file.read()

    chunks = split_into_chunks(
        extracted_text,
        "ATS Greens Village Brochure.pdf"
    )

    results = embed_chunks(chunks)

    print("Total chunks:", len(results))
    print("Vector dimensions:", len(results[0]["embedding"]))

    print("\nFirst chunk metadata:")
    print(results[0]["metadata"])

    print("\nFirst 10 vector values:")
    print(results[0]["embedding"][:10])
