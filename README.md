# llm-utils

Small, typed, tested Python utilities for building LLM applications.

## Status

Work in progress.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Quick example

```python
from llm_utils import ChatRequest, render, estimate_messages_tokens

system = render("You are a {{role}}. Answer in {{style}} style.", {"role": "tutor", "style": "concise"})
req = ChatRequest(model="your-model").add("system", system).add("user", "Explain dataclasses.")

print(req.to_payload())
print("approx tokens:", estimate_messages_tokens(req.messages))
```

## What's inside

| Module | Purpose |
|---|---|
| `messages.py` | Frozen `Message` and validated `ChatRequest` dataclasses |
| `prompts.py` | `{{variable}}` templates that fail loudly on missing or unused variables |
| `tokens.py` | Dependency-free token estimate (about 4 characters per token, a heuristic) |

## Roadmap

- [x] Project scaffold, packaging, tests
- [x] Typed message and request models
- [x] Prompt templating with validation
- [x] Token estimation (cost estimation next)
- [ ] Retry and rate-limit helpers
- [ ] Provider-agnostic client wrapper

## License

MIT
