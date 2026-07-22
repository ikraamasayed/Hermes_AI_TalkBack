from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()

@dataclass(frozen=True)
class Settings:
    provider: str
    model: str
    nvidia_key: str

settings = Settings(
    provider=os.getenv("PROVIDER", "nim"),
    model=os.getenv("MODEL", ""),
    nvidia_key=os.getenv("NVIDIA_API_KEY", ""),
)