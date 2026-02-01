from recall import recall_learning

def recall_service(query: str, k: int = 5):
    if not query or not query.strip():
        return {
            "success": False,
            "results": []
        }

    results = recall_learning(query, k)

    return {
        "success": True,
        "results": results
    }