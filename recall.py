from memory import collection
from embeddings import embed

def recall_learning(query, k=5, topic=None):
    where = {"topic": topic} if topic else None

    result = collection.query(
        query_embeddings=[embed(query)],  # 👈 MANUAL embedding
        n_results=k,
        where=where
    )

    return result["documents"][0]