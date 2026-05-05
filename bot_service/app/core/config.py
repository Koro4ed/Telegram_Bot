from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENROUTER_API_KEY: str
    OPENROUTER_BASE_URL: str = "https://openrouter.ai/api/v1"
    OPENROUTER_MODEL: str = "openai/gpt-3.5-turbo"
    TELEGRAM_BOT_TOKEN: str
    BOT_TOKEN: str

    JWT_SECRET: str
    JWT_ALG: str = "HS256"

    REDIS_URL: str
    RABBITMQ_URL: str

    class Config:
        env_file = ".env"

settings = Settings()
