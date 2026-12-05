"""Utility helpers for the helpme2 application."""


from __future__ import annotations

import re
from typing import Iterable


def slugify(text: str) -> str:
    """Convert text into a URL-friendly slug."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"[\s-]+", "-", text)


def chunked(iterable: Iterable[str], size: int) -> list[list[str]]:
    """Yield successive size-sized chunks from iterable."""
    if size <= 0:
        raise ValueError("size must be positive")
    buffer: list[str] = []
    chunks: list[list[str]] = []
    for item in iterable:
        buffer.append(item)
        if len(buffer) == size:
            chunks.append(buffer)
            buffer = []
    if buffer:
        chunks.append(buffer)
    return chunks
