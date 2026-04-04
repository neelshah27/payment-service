import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    api_url: str
    timeout_seconds: float
    max_retries: int


def load_from_env() -> Config:
    return Config(
        api_url=os.environ.get("PAYMENTS_API_URL", "https://api.example.com"),
        timeout_seconds=float(os.environ.get("PAYMENTS_TIMEOUT", "5.0")),
        max_retries=int(os.environ.get("PAYMENTS_MAX_RETRIES", "3")),
    )
