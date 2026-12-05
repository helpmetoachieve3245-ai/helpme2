"""Core business logic for the helpme2 application."""


from __future__ import annotations

from dataclasses import dataclass
from typing import List

from helpme2.models import Result


@dataclass(frozen=True)
class Config:
    """Application configuration."""
    prefix: str = "APP"
    enabled: bool = True


def greet(name: str, config: Config | None = None) -> str:
    """Return a personalized greeting."""
    cfg = config or Config()
    if not cfg.enabled:
        return "Greetings are disabled."
    return f"{cfg.prefix}: Hello, {name}! Welcome to helpme2."


def process_data(items: List[str], config: Config | None = None) -> Result:
    """Process a list of strings into a Result object."""
    cfg = config or Config()
    cleaned = [item.strip() for item in items if item and item.strip()]
    return Result(
        items=cleaned,
        count=len(cleaned),
        prefix=cfg.prefix,
        enabled=cfg.enabled,
    )
