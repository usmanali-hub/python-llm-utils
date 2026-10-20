import pytest

from llm_utils import ChatRequest, FakeClient, LLMClient


def req(text="hello"):
    return ChatRequest(model="demo").add("user", text)


def test_base_class_is_abstract():
    with pytest.raises(TypeError):
        LLMClient()  # type: ignore[abstract]


def test_fake_client_returns_replies_in_cycle():
    c = FakeClient(["a", "b"])
    assert [c.chat(req()).text for _ in range(3)] == ["a", "b", "a"]


def test_usage_is_tracked():
    c = FakeClient(["x" * 8])
    c.chat(req("y" * 8))
    c.chat(req("y" * 8))
    assert c.usage.calls == 2
    assert c.usage.total_tokens == c.usage.input_tokens + c.usage.output_tokens > 0


def test_empty_request_rejected_and_not_counted():
    c = FakeClient()
    with pytest.raises(ValueError):
        c.chat(ChatRequest(model="demo"))
    assert c.usage.calls == 0


def test_requests_are_recorded():
    c = FakeClient()
    r = req("hi")
    c.chat(r)
    assert c.requests == [r]


def test_usage_not_shared_between_clients():
    a, b = FakeClient(), FakeClient()
    a.chat(req())
    assert b.usage.calls == 0
