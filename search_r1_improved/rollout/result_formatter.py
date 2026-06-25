"""Formatting helpers for inserting retriever observations into rollout context."""

from collections.abc import Mapping, Sequence


def _clip(text: object, max_chars: int) -> str:
    value = "" if text is None else str(text).strip()
    if max_chars >= 0:
        return value[:max_chars]
    return value


def format_search_results(
    results: Sequence[Mapping[str, object]],
    max_chars_per_result: int = 1000,
) -> str:
    """Format retrieved documents using the standardized observation block."""

    lines = ["[Search Results]"]
    for idx, item in enumerate(results, start=1):
        title = _clip(item.get("title", ""), max_chars_per_result)
        text = _clip(item.get("text", ""), max_chars_per_result)
        lines.append(f"{idx}. {title}\n   {text}")
    return "\n\n".join(lines)
