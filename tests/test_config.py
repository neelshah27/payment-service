import os

from payments.config import load_from_env


def test_load_uses_defaults(monkeypatch):
    for var in ("PAYMENTS_API_URL", "PAYMENTS_TIMEOUT", "PAYMENTS_MAX_RETRIES"):
        monkeypatch.delenv(var, raising=False)
    cfg = load_from_env()
    assert cfg.api_url.startswith("https://")
    assert cfg.timeout_seconds == 5.0
    assert cfg.max_retries == 3


def test_load_respects_env(monkeypatch):
    monkeypatch.setenv("PAYMENTS_TIMEOUT", "10.5")
    monkeypatch.setenv("PAYMENTS_MAX_RETRIES", "7")
    cfg = load_from_env()
    assert cfg.timeout_seconds == 10.5
    assert cfg.max_retries == 7
