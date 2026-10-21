# Changelog

## 0.1.0

- Typed `Message` and `ChatRequest` dataclasses with validation
- `{{variable}}` prompt templating that raises on missing or unused variables
- Dependency-free token estimation
- Abstract `LLMClient` with `UsageTracker` and a deterministic `FakeClient`
- Strict mypy, ruff, pytest, CI on Python 3.10-3.13
