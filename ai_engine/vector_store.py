
import os
import json
import faiss
import numpy as np

from ai_engine.embeddings import generate_embeddings


class VectorStore:

    def __init__(self, dimension=384):
        self.dimension = dimension
        self.index = faiss.IndexFlatIP(dimension)
        self.chunks = []

    def add_chunks(self, embedded_chunks):
        """Add embedded brochure chunks to FAISS."""

        if not embedded_chunks:
            return

        vectors = np.array(
            [chunk["embedding"] for chunk in embedded_chunks],
            dtype="float32"
        )

        if vectors.shape[1] != self.dimension:
            raise ValueError("Embedding dimension mismatch.")

        faiss.normalize_L2(vectors)

        self.index.add(vectors)

        for chunk in embedded_chunks:
            self.chunks.append({
                "text": chunk["text"],
                "metadata": chunk["metadata"]
            })

    def save(self, folder="vector_store"):
        """Save FAISS index and chunk information."""

        os.makedirs(folder, exist_ok=True)

        faiss.write_index(
            self.index,
            os.path.join(folder, "property_index.faiss")
        )

        with open(
            os.path.join(folder, "chunks.json"),
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(self.chunks, file, ensure_ascii=False, indent=4)

        print("Vector database saved successfully.")

    def load(self, folder="vector_store"):
        """Load previously saved index and chunks."""

        index_path = os.path.join(folder, "property_index.faiss")
        chunks_path = os.path.join(folder, "chunks.json")

        self.index = faiss.read_index(index_path)

        with open(chunks_path, "r", encoding="utf-8") as file:
            self.chunks = json.load(file)

        print("Vector database loaded successfully.")

    def search(self, query, top_k=3):
        """Find the most relevant brochure chunks."""

        if self.index.ntotal == 0:
            return []

        query_vector = generate_embeddings([query])
        query_vector = np.array(query_vector, dtype="float32")

        faiss.normalize_L2(query_vector)

        scores, indices = self.index.search(
            query_vector,
            min(top_k, self.index.ntotal)
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index == -1:
                continue

            results.append({
                "text": self.chunks[index]["text"],
                "metadata": self.chunks[index]["metadata"],
                "similarity_score": float(score)
            })

        return results



if __name__ == "__main__":

    import glob
    import os

    from ai_engine.chunking import split_into_chunks
    from ai_engine.embeddings import embed_chunks

    all_chunks = []

    text_files = glob.glob("extracted_text/*.txt")

    print("Brochures found:", len(text_files))

    for file_path in text_files:

        source_document = os.path.basename(file_path).replace(
            ".txt", ".pdf"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            extracted_text = file.read()

        chunks = split_into_chunks(
            extracted_text,
            source_document
        )

        all_chunks.extend(chunks)

        print(source_document, "->", len(chunks), "chunks")

    print("\nTotal chunks:", len(all_chunks))

    embedded_chunks = embed_chunks(all_chunks)

    store = VectorStore()
    store.add_chunks(embedded_chunks)
    store.save()

    results = store.search(
        "Which properties have swimming pools and other amenities?",
        top_k=5
    )

    print("\nCross-property search results:")

    for result in results:
        print("\nDocument:", result["metadata"]["source_document"])
        print("Page:", result["metadata"]["page_number"])
        print("Score:", round(result["similarity_score"], 3))
        print("Text:", result["text"][:300])
