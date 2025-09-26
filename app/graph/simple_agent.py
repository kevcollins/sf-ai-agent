from typing import TypedDict
from langchain_openai import ChatOpenAI
from app.config import settings
import json


class ChatResult(TypedDict):
    answer: str


def build_model() -> ChatOpenAI:
    key = settings.openai_api_key
    if not key:
        raise RuntimeError("Missing OPENAI_API_KEY in environment or .env file")
    # Pass the key explicitly so the client doesn't need OS env
    return ChatOpenAI(api_key=key, model="gpt-4o-mini", temperature=0)


SYSTEM = (
    "You are a concise enterprise assistant. "
    'Always respond in strict JSON: {"answer": string} and nothing else.'
)


def ask(question: str) -> ChatResult:
    llm = build_model()
    msg = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    resp = llm.invoke(msg)
    text = getattr(resp, "content", str(resp)).strip()
    if not text.startswith("{"):
        return {"answer": text}
    try:
        data = json.loads(text)
        if not isinstance(data.get("answer"), str):
            return {"answer": str(data)}
        return data  # type: ignore[return-value]
    except (json.JSONDecodeError, TypeError):
        return {"answer": text}
