from pathlib import Path

from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS


BASE_DIR = Path(__file__).resolve().parents[1]
VECTOR_DB_DIR = BASE_DIR / "customer_support_vector_db"


def retrieve_context(question):
    embedding = OllamaEmbeddings(model="nomic-embed-text")

    vector_db = FAISS.load_local(
        str(VECTOR_DB_DIR),
        embedding,
        allow_dangerous_deserialization=True
    )

    retriever = vector_db.as_retriever(
        search_kwargs={"k": 3}
    )

    docs = retriever.invoke(question)

    context = ""

    for i, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "unknown")

        context += f"\nDocument {i}\n"
        context += f"Source: {source}\n"
        context += f"Content: {doc.page_content}\n"

    return context