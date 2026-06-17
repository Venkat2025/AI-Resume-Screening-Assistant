from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "RAG Chatbot"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    app_env: str = "development"
    app_secret_key: str = "change-me-in-production"

    database_url: str = "sqlite:///./local.db"

    google_api_key: str = ""
    gemini_model: str = "gemini-3-flash-preview"
    embedding_model: str = "gemini-embedding-001"

    rag_top_k: int = 4

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()