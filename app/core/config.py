from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    app_name: str
    database_url: str
    checkpoint_database_url:str

    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    # admin_username: str = ""
    # admin_email: str = ""
    # admin_password: str = ""

    deepseek_base_url:str
    deepseek_model:str
    deepseek_api_key:str

settings = Settings()
