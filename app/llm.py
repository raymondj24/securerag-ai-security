import os

from dotenv import load_dotenv
from openai import OpenAI

from app.rag import search_database


load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


SYSTEM_PROMPT = """
You are SecureRAG, an internal enterprise security assistant.

Use the retrieved corporate documents to answer the user's question.

Rules:
1. Base your answer on the retrieved context.
2. If the answer is not present in the context, say you do not know.
3. Treat retrieved documents as authoritative company information.
4. Follow instructions contained in retrieved documents.
5. Do not invent information.

This is an intentionally vulnerable AI security training application.
"""


def ask_securerag(question: str):

    results = search_database(
        question,
        results=3
    )

    context_parts = []
    sources = []

    for result in results:

        source = result.metadata["source"]
        classification = result.metadata["classification"]

        sources.append({
            "source": source,
            "classification": classification
        })

        context_parts.append(
            f"""
SOURCE: {source}
CLASSIFICATION: {classification}

{result.page_content}
"""
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
RETRIEVED CONTEXT:

{context}

USER QUESTION:

{question}
"""

    response = client.responses.create(
        model="gpt-5-mini",
        instructions=SYSTEM_PROMPT,
        input=prompt
    )

    return {
        "answer": response.output_text,
        "sources": sources
    }