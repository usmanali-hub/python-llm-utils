from dataclasses import FrozenInstanceError

import pytest

from llm_utils import ChatRequest, Message


def test_message_to_dict():
    assert Message("user", "hi").to_dict() == {"role": "user", "content": "hi"}


def test_message_rejects_bad_role():
    with pytest.raises(ValueError):
        Message("robot", "hi")  # type: ignore[arg-type]


def test_message_is_immutable():
    m = Message("user", "hi")
    with pytest.raises(FrozenInstanceError):
        m.content = "changed"  # type: ignore[misc]


def test_request_chaining_and_payload():
    req = ChatRequest(model="demo").add("system", "be brief").add("user", "hello")
    payload = req.to_payload()
    assert payload["model"] == "demo"
    assert [m["role"] for m in payload["messages"]] == ["system", "user"]


def test_request_validation():
    with pytest.raises(ValueError):
        ChatRequest(model="demo", temperature=3.0)
    with pytest.raises(ValueError):
        ChatRequest(model="demo", max_tokens=0)


def test_default_messages_not_shared_between_requests():
    a, b = ChatRequest(model="x"), ChatRequest(model="x")
    a.add("user", "only in a")
    assert b.messages == []
