from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "EUDR GeoAI"
    ENV: str = "development"

settings = Settings()
