# app/api.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.config import settings
from app.graph.simple_agent import ask

app = FastAPI(title="SF AI Agent API")


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    answer: str


@app.get("/health")
def health():
    return {"ok": True, "has_openai_key": bool(settings.openai_api_key)}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        result = ask(req.message)
        return ChatResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
