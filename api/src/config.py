from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL:str
    ACCESS_TOKEN_EXPIRY: int
    VERSION: str
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

config = Settings()