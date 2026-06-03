from pydantic_settings import BaseSettings
from typing import Optional, List


class Settings(BaseSettings):
    DEFAULT_PROVIDER: str = "gemini"
    DEFAULT_MODEL: str = "gemini-2.0-flash"
    GEMINI_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    TAVILY_API_KEY: Optional[str] = None
    GEMINI_USER_MODEL: str = "gemini-2.0-flash"
    OPENAI_USER_MODEL: str = "gpt-4o-mini"
    ALLOWED_ORIGINS: str = "http://localhost:3000"
    REQUEST_TIMEOUT: int = 30
    LLM_TIMEOUT: int = 120
    MAX_CONTENT_CHARS: int = 15000
    MAX_RETRIES: int = 2
    QUALITY_THRESHOLD: int = 70
    MAX_REWRITE_ATTEMPTS: int = 2

    model_config = {"env_file": ".env", "extra": "ignore"}

    def allowed_origins_list(self) -> List[str]:
        return [o.strip() for o in self.ALLOWED_ORIGINS.split(",")]


settings = Settings()
