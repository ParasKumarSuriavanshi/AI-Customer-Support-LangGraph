import os
from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS


BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"
VECTOR_DB_DIR = BASE_DIR / "customer_support_vector_db"

documents = []

for file in os.listdir(KNOWLEDGE_BASE_DIR):
    if file.endswith(".txt"):
        path = KNOWLEDGE_BASE_DIR / file

        loader = TextLoader(str(path), encoding="utf-8")
        docs = loader.load()

        for doc in docs:
            doc.metadata["source"] = file

        documents.extend(docs)

print(f"Loaded {len(documents)} documents.")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks.")

embedding = OllamaEmbeddings(model="nomic-embed-text")

vector_db = FAISS.from_documents(chunks, embedding)

vector_db.save_local(str(VECTOR_DB_DIR))

print("Vector database is created successfully.")
print(f"Saved at: {VECTOR_DB_DIR}")