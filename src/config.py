import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
    hindsight_url: str = os.getenv("HINDSIGHT_API_URL", "http://localhost:8888")
    groq_api_key: str = os.getenv("GROQ_API_KEY", "")
    groq_model: str = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
    memory_prefix: str = os.getenv("HINDSIGHT_BANK_PREFIX", "recalliq")

settings = Settings()
