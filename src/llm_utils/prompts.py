"""Prompt templating with explicit validation of variables."""

from __future__ import annotations

import re
from collections.abc import Mapping

_PLACEHOLDER = re.compile(r"\{\{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\}\}")


def template_variables(template: str) -> set[str]:
    """Return the set of variable names used in a ``{{name}}`` template."""
    return set(_PLACEHOLDER.findall(template))


def render(template: str, variables: Mapping[str, object]) -> str:
    """Fill ``{{name}}`` placeholders.

    Raises ``KeyError`` if a variable is missing and ``ValueError`` if an
    unused variable is passed, so prompt bugs fail loudly instead of silently.
    """
    needed = template_variables(template)
    missing = needed - variables.keys()
    if missing:
        raise KeyError(f"missing template variables: {sorted(missing)}")
    extra = variables.keys() - needed
    if extra:
        raise ValueError(f"unused template variables: {sorted(extra)}")
    return _PLACEHOLDER.sub(lambda m: str(variables[m.group(1)]), template)
