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

def add_learning(text, topic, extra_metadata=None, reminder=None):
    metadata = {
        "topic": topic
    }

    if extra_metadata:
        metadata.update(extra_metadata)

    if reminder:
        metadata["reminder"] = reminder

    collection.add(
        documents=[text],
        metadatas=[metadata],
        ids=[str(uuid.uuid4())]
    )
   