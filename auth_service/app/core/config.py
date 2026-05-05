from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "auth-service"
    JWT_SECRET: str = "supersecret"
    JWT_ALG: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    SQLITE_PATH: str = "auth.db"

settings = Settings()
