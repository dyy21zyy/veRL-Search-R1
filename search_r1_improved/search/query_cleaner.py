"""Utilities for normalizing model-generated search queries."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CleanedQuery:
    """Result of query normalization."""

    text: str
    is_empty: bool
    is_valid: bool
    was_truncated: bool = False


def clean_query(query: str | None, max_chars: int = 256) -> CleanedQuery:
    """Strip whitespace, cap length, and mark empty queries invalid."""

    text = "" if query is None else str(query).strip()
    was_truncated = False
    if max_chars >= 0 and len(text) > max_chars:
        text = text[:max_chars]
        was_truncated = True
    is_empty = len(text) == 0
    return CleanedQuery(
        text=text,
        is_empty=is_empty,
        is_valid=not is_empty,
        was_truncated=was_truncated,
    )
