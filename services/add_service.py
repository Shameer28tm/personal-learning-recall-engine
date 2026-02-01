from memory import add_learning

def add_learning_service(text: str, topic: str = "general"):
    if not text or not text.strip():
        return {
            "success": False,
            "message": "Learning text cannot be empty"
        }

    add_learning(text, topic)

    return {
        "success": True,
        "message": "Learning saved successfully"
    }