from fastapi import FastAPI
from pydantic import BaseModel
from services.add_service import add_learning_service
from services.recall_service import recall_service

app = FastAPI(
    title="RecallOS API",
    description="Backend API for personal semantic learning recall",
    version="2.2.0"
)

# ---------- Request Models ----------

class AddLearningRequest(BaseModel):
    text: str
    topic: str | None = "general"

class RecallRequest(BaseModel):
    query: str
    k: int = 5

# ---------- Routes ----------

@app.get("/")
def health_check():
    return {"status": "ok", "message": "RecallOS API running"}

@app.post("/add")
def add_learning(req: AddLearningRequest):
    return add_learning_service(req.text, req.topic)

@app.post("/recall")
def recall(req: RecallRequest):
    return recall_service(req.query, req.k)