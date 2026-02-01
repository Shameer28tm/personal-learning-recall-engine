# memory.py
import chromadb
from chromadb.config import Settings
from datetime import date
import uuid
from embeddings import embed

client = chromadb.Client(
    Settings(persist_directory="data/chroma")
)

collection = client.get_or_create_collection(
    name="learning_memory"
)

def add_learning(text, topic="general", source="self"):
    collection.add(
        documents=[text],
        embeddings=[embed(text)],   # 👈 MANUAL embedding
        metadatas=[{
            "date": str(date.today()),
            "topic": topic,
            "source": source
        }],
        ids=[str(uuid.uuid4())]
    )
   