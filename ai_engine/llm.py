
import ollama

MODEL_NAME = "qwen2.5:3b"


def generate_answer(question, context):

    if not context or not context.strip():
        return "This information is not available in the uploaded brochures."

    instructions = """
    You are PropIntel AI, a property document intelligence assistant.

    Answer the user's question using ONLY the supplied brochure context.

    STRICT RULES:

    1. Never invent, assume, or estimate property information.
    2. Every factual claim must have a source citation.
    3. Use this citation format:
       [Source: document name, Page: page number]
    4. Cite each claim using the page that directly supports it.
    5. Never assign one page citation to information found on another page.
    6. Do not mix information from different properties.
    7. Do not add marketing language or outside knowledge.
    8. If information is missing, say:
       "This information is not available in the uploaded brochures."
    9. If sources conflict, explain the conflict and cite both sources.
    10. Keep answers clear, factual, and concise.

    IMPORTANT:
    A retrieved passage is evidence only for what it explicitly states.
    Related terms are not proof of a feature.
    For example, "pool deck" alone does not confirm a swimming pool.
    """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": instructions
            },
            {
                "role": "user",
                "content": f"""
                BROCHURE EVIDENCE:
                {context}

                QUESTION:
                {question}

                Answer with source citations for every factual claim.
                """
            }
        ],
        options={
            "temperature": 0
        }
    )

    return response["message"]["content"]
