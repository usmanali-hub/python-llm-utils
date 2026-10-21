# llm-utils

![CI](https://github.com/usmanali-hub/python-llm-utils/actions/workflows/ci.yml/badge.svg)

Small, typed, tested Python utilities for building LLM applications.

## Status

Version 0.1.0. Typed, tested, and checked in CI.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
ruff check . && mypy && pytest
```

## Quick example

```python
from llm_utils import ChatRequest, render, estimate_messages_tokens

system = render(
    "You are a {{role}}. Answer in {{style}} style.", {"role": "tutor", "style": "concise"}
)
req = ChatRequest(model="your-model").add("system", system).add("user", "Explain dataclasses.")

print(req.to_payload())
print("approx tokens:", estimate_messages_tokens(req.messages))
```

### Client example

```python
from llm_utils import ChatRequest, FakeClient

client = FakeClient(["Dataclasses reduce boilerplate."])
resp = client.chat(ChatRequest(model="demo").add("user", "Why dataclasses?"))
print(resp.text, client.usage.total_tokens)
```

## What's inside

| Module | Purpose |
|---|---|
| `messages.py` | Frozen `Message` and validated `ChatRequest` dataclasses |
| `prompts.py` | `{{variable}}` templates that fail loudly on missing or unused variables |
| `client.py` | Abstract `LLMClient` (inheritance), `UsageTracker` (composition), `FakeClient` for tests |
| `tokens.py` | Dependency-free token estimate (about 4 characters per token, a heuristic) |

## Roadmap

- [x] Project scaffold, packaging, tests
- [x] Typed message and request models
- [x] Prompt templating with validation
- [x] Token estimation (cost estimation next)
- [ ] Retry and rate-limit helpers
- [x] Client base class, usage tracking, fake client (real providers next)

## License

MIT
