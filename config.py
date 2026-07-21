from dotenv import load_dotenv
import os

load_dotenv()
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    provider: str
    model: str
    nvidia_key: str
    # openai_key: str

settings = Settings(provider=os.getenv("PROVIDER"),
                    model=os.getenv("MODEL"),
                    nvidia_key=os.getenv("NVIDIA_API_KEY"))