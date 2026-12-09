from pydantic_settings import BaseSettings, SettingsConfigDict

CORS_ORIGINS = ["https://localhost:5173"]


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    # ALGORITHM: str = "HS256"
    # ACCESS_TOKEN_EXPIRY: int = 30
    # CMC_API_KEY: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
