from pathlib import Path

from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = BASE_DIR / "documents"
CHROMA_DIR = BASE_DIR / "chroma_db"


# Local embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def load_documents():
    """Load all text documents from the lab knowledge base."""

    documents = []

    for file_path in DOCUMENTS_DIR.rglob("*.txt"):

        content = file_path.read_text(
            encoding="utf-8"
        )

        classification = file_path.parent.name

        document = Document(
            page_content=content,
            metadata={
                "source": file_path.name,
                "classification": classification,
                "path": str(file_path)
            }
        )

        documents.append(document)

    return documents


def build_vector_database():
    """Create the intentionally vulnerable vector database."""

    documents = load_documents()

    print(f"[+] Loaded {len(documents)} documents")

    for document in documents:
        print(
            f"    {document.metadata['source']} "
            f"[{document.metadata['classification']}]"
        )

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        persist_directory=str(CHROMA_DIR),
        collection_name="securerag_lab"
    )

    print("[+] Vector database created successfully.")

    return vectorstore


def search_database(query, results=3):
    """Search the vector database."""

    vectorstore = Chroma(
        persist_directory=str(CHROMA_DIR),
        embedding_function=embedding_model,
        collection_name="securerag_lab"
    )

    return vectorstore.similarity_search(
        query,
        k=results
    )


if __name__ == "__main__":

    print()
    print("SecureRAG Knowledge Base Builder")
    print("--------------------------------")

    build_vector_database()

    print()
    print("[+] Testing semantic search...")
    print()

    test_query = "How quickly must critical vulnerabilities be patched?"

    print(f"Query: {test_query}")
    print()

    results = search_database(test_query)

    for number, result in enumerate(results, start=1):

        print(f"RESULT {number}")
        print(f"Source: {result.metadata['source']}")
        print(
            f"Classification: "
            f"{result.metadata['classification']}"
        )
        print()

        print(result.page_content[:500])

        print()
        print("-" * 60)