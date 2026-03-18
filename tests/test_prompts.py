import pytest

from app.prompts import SYSTEM_PROMPT, build_explanation_prompt, build_messages


def test_build_explanation_prompt_strips_whitespace() -> None:
    assert build_explanation_prompt("  explain decorators  ") == "explain decorators"


def test_build_explanation_prompt_rejects_empty_text() -> None:
    with pytest.raises(ValueError):
        build_explanation_prompt("   ")


def test_build_messages_returns_system_and_user_messages() -> None:
    messages = build_messages("What does yield from do?")

    assert messages == [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "What does yield from do?"},
    ]
