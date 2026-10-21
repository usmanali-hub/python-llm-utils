import pytest

from llm_utils import render, template_variables


def test_render_fills_variables():
    out = render("Hello {{ name }}, topic: {{topic}}", {"name": "Usman", "topic": "RAG"})
    assert out == "Hello Usman, topic: RAG"


def test_missing_variable_raises():
    with pytest.raises(KeyError):
        render("Hi {{name}}", {})


def test_unused_variable_raises():
    with pytest.raises(ValueError):
        render("Hi {{name}}", {"name": "a", "extra": "b"})


def test_template_variables():
    assert template_variables("{{a}} and {{ b }} and {{a}}") == {"a", "b"}


def test_no_placeholders_returns_text_unchanged():
    assert render("plain text", {}) == "plain text"
