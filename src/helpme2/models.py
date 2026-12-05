"""Data models for the helpme2 application."""


from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass
class User:
    """A user of the application."""
    name: str
    email: str
    active: bool = True

    def is_active(self) -> bool:
        return self.active


@dataclass
class Result:
    """The result of processing data."""
    items: List[str] = field(default_factory=list)
    count: int = 0
    prefix: str = "APP"
    enabled: bool = True

    def summary(self) -> str:
        status = "enabled" if self.enabled else "disabled"
        return f"[{self.prefix}] {self.count} item(s) processed ({status})"
