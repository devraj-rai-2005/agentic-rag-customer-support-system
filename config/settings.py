from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    GOOGLE_API_KEY: str
    MODEL_NAME: str

    CHROMA_PATH: str

    REDIS_HOST: str
    REDIS_PORT: int

    LANGCHAIN_API_KEY: str | None = None
    LANGCHAIN_TRACING_V2: bool = False
    LANGCHAIN_PROJECT: str

    CONFIDENCE_THRESHOLD: float = 0.7
    MAX_HISTORY: int = 10

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()