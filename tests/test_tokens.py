from llm_utils import Message, estimate_messages_tokens, estimate_tokens


def test_empty_text_is_zero():
    assert estimate_tokens("") == 0


def test_short_text_is_at_least_one():
    assert estimate_tokens("a") == 1


def test_rounds_up():
    assert estimate_tokens("a" * 9) == 3


def test_messages_include_overhead():
    msgs = [Message("user", "a" * 8), Message("assistant", "b" * 4)]
    assert estimate_messages_tokens(msgs) == (2 + 4) + (1 + 4)
