"""Rough token estimation without any external tokenizer."""

from __future__ import annotations

from .messages import Message

CHARS_PER_TOKEN = 4  # common English-text heuristic, not exact
PER_MESSAGE_OVERHEAD = 4  # approximate role/formatting tokens per message


def estimate_tokens(text: str) -> int:
    """Estimate tokens in ``text`` (heuristic: about 4 characters per token)."""
    if not text:
        return 0
    return max(1, -(-len(text) // CHARS_PER_TOKEN))


def estimate_messages_tokens(messages: list[Message]) -> int:
    """Estimate tokens for a list of messages including per-message overhead."""
    return sum(estimate_tokens(m.content) + PER_MESSAGE_OVERHEAD for m in messages)
