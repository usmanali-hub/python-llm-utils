"""llm-utils: small, typed, tested helpers for LLM applications."""

from .client import ChatResponse, FakeClient, LLMClient, UsageTracker
from .messages import ChatRequest, Message, Role
from .prompts import render, template_variables
from .tokens import estimate_messages_tokens, estimate_tokens

__version__ = "0.1.0"

__all__ = [
    "ChatResponse",
    "FakeClient",
    "LLMClient",
    "UsageTracker",
    "ChatRequest",
    "Message",
    "Role",
    "render",
    "template_variables",
    "estimate_tokens",
    "estimate_messages_tokens",
]
