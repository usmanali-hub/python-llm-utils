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

## Roadmap

- [x] Project scaffold, packaging, tests
- [ ] Typed message and request models
- [ ] Prompt templating with validation
- [ ] Token and cost estimation
- [ ] Retry and rate-limit helpers
- [ ] Provider-agnostic client wrapper

## License

MIT
