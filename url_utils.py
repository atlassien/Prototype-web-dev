"""URL normalization helpers that can be tested without starting Qt."""

from __future__ import annotations


def normalize_url(value: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError("A URL is required.")
    if "://" not in cleaned:
        cleaned = "https://" + cleaned
    return cleaned
