from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Task Validation API"
    DEBUG: bool = True

settings = Settings()