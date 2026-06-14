from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_URL: str
    SECRET_KEY: str
    REFRESH_SECRET_KEY: str
    SMTP_EMAIL: str
    SMTP_PASSWORD: str
    class Config:
        env_file = ".env"

settings = Settings()
