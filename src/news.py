"""Immutable news event."""
from dataclasses import dataclass


@dataclass(frozen=True)
class News:
    """Carry the reporter identity and headline to every subscriber."""

    reporter_name: str
    headline: str
