
from ai_engine.vector_store import VectorStore
from ai_engine.llm import generate_answer


def ask_question(question, top_k=8):

    store = VectorStore()
    store.load()

    results = store.search(
        question,
        top_k=top_k
    )

    if not results:
        return "No relevant information was found in the uploaded brochures."

    context_parts = []

    for result in results:

        source = result["metadata"]["source_document"]
        page = result["metadata"]["page_number"]
        text = result["text"]

        evidence = f"""
[SOURCE: {source} | PAGE: {page}]

{ text }
"""

        context_parts.append(evidence)

    context = "\n\n".join(context_parts)

    answer = generate_answer(
        question=question,
        context=context
    )

    return answer


if __name__ == "__main__":

    questions = [
        "Tell me about ATS Greens Village.",
        "How many towers does ATS Greens Village have?",
        "Which amenities are mentioned in its brochure?",
        "What is the exact contact email mentioned in the brochure?"
    ]

    for question in questions:

        print("\n" + "=" * 60)
        print("QUESTION:", question)

        answer = ask_question(question)

        print("\nANSWER:")
        print(answer)
