"""Client abstraction: inheritance for providers, composition for usage tracking."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from .messages import ChatRequest
from .tokens import estimate_messages_tokens, estimate_tokens


@dataclass(frozen=True)
class ChatResponse:
    text: str
    model: str
    input_tokens: int
    output_tokens: int


@dataclass
class UsageTracker:
    """Accumulates call and token counts. Composed into every client."""

    calls: int = 0
    input_tokens: int = 0
    output_tokens: int = 0

    def record(self, response: ChatResponse) -> None:
        self.calls += 1
        self.input_tokens += response.input_tokens
        self.output_tokens += response.output_tokens

    @property
    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens


class LLMClient(ABC):
    """Base class. Subclasses implement ``_complete``; ``chat`` adds validation and tracking."""

    def __init__(self) -> None:
        self.usage = UsageTracker()

    @abstractmethod
    def _complete(self, request: ChatRequest) -> ChatResponse:
        """Provider-specific call. Must return a ChatResponse."""

    def chat(self, request: ChatRequest) -> ChatResponse:
        if not request.messages:
            raise ValueError("request must contain at least one message")
        response = self._complete(request)
        self.usage.record(response)
        return response


class FakeClient(LLMClient):
    """Deterministic client for tests and demos: cycles through canned replies."""

    def __init__(self, replies: list[str] | None = None) -> None:
        super().__init__()
        self._replies = replies or ["ok"]
        self._i = 0
        self.requests: list[ChatRequest] = []

    def _complete(self, request: ChatRequest) -> ChatResponse:
        self.requests.append(request)
        text = self._replies[self._i % len(self._replies)]
        self._i += 1
        return ChatResponse(
            text=text,
            model=request.model,
            input_tokens=estimate_messages_tokens(request.messages),
            output_tokens=estimate_tokens(text),
        )
