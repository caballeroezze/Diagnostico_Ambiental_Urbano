import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    rules_path: str


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    rules_path = os.getenv("CONFIG_RULES_PATH", "./config/rules.yaml")
    return Settings(rules_path=rules_path)

