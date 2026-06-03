from typing import Optional, Tuple
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from app.core.config import settings


def get_llm(llm_mode: str, api_key: Optional[str] = None) -> Tuple[BaseChatModel, str, str]:
    """Returns (llm, provider_name, model_name)."""
    if llm_mode == "gemini_user":
        model = settings.GEMINI_USER_MODEL
        return (
            ChatGoogleGenerativeAI(model=model, google_api_key=api_key, temperature=0.7, max_output_tokens=8192),
            "gemini",
            model,
        )

    if llm_mode == "openai_user":
        model = settings.OPENAI_USER_MODEL
        return (
            ChatOpenAI(model=model, api_key=api_key, temperature=0.7, max_tokens=8192),
            "openai",
            model,
        )

    # app_default
    if settings.DEFAULT_PROVIDER == "openai":
        model = settings.DEFAULT_MODEL
        return (
            ChatOpenAI(model=model, api_key=settings.OPENAI_API_KEY, temperature=0.7, max_tokens=8192),
            "openai",
            model,
        )

    model = settings.DEFAULT_MODEL
    return (
        ChatGoogleGenerativeAI(model=model, google_api_key=settings.GEMINI_API_KEY, temperature=0.7, max_output_tokens=8192),
        "gemini",
        model,
    )
