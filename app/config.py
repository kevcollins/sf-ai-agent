from pydantic_settings import BaseSettings
from dotenv import load_dotenv  # add this

load_dotenv()  # add this to populate os.environ from .env


class Settings(BaseSettings):
    openai_api_key: str | None = None
    salesforce_instance_url: str | None = None
    salesforce_access_token: str | None = None

    class Config:
        env_file = ".env"


settings = Settings()
