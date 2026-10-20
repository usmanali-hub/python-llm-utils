"""Typed chat message and request models built on dataclasses."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

Role = Literal["system", "user", "assistant"]
_VALID_ROLES = ("system", "user", "assistant")


@dataclass(frozen=True)
class Message:
    """A single chat message. Immutable so it is safe to share and cache."""

    role: Role
    content: str

    def __post_init__(self) -> None:
        if self.role not in _VALID_ROLES:
            raise ValueError(f"invalid role {self.role!r}, expected one of {_VALID_ROLES}")
        if not isinstance(self.content, str):
            raise TypeError("content must be a string")

    def to_dict(self) -> dict[str, str]:
        return {"role": self.role, "content": self.content}


@dataclass
class ChatRequest:
    """A provider-agnostic chat request."""

    model: str
    messages: list[Message] = field(default_factory=list)
    temperature: float = 0.7
    max_tokens: int = 1024

    def __post_init__(self) -> None:
        if not 0.0 <= self.temperature <= 2.0:
            raise ValueError("temperature must be between 0.0 and 2.0")
        if self.max_tokens <= 0:
            raise ValueError("max_tokens must be positive")

    def add(self, role: Role, content: str) -> "ChatRequest":
        """Append a message and return self so calls can be chained."""
        self.messages.append(Message(role, content))
        return self

    def to_payload(self) -> dict[str, Any]:
        return {
            "model": self.model,
            "messages": [m.to_dict() for m in self.messages],
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }
