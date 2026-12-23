from langchain_groq import ChatGroq
from pydantic import SecretStr

from app.core.config import get_settings


def get_chat_model() -> ChatGroq:
    settings = get_settings()
    if not settings.groq_api_key.strip():
        raise RuntimeError("GROQ_API_KEY is missing")

    return ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=SecretStr(settings.groq_api_key),
        temperature=0,
    )
