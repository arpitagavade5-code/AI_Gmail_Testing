
import json
from types import SimpleNamespace

import agent.test_agent as test_agent


def mock_gemini(monkeypatch, categories):
    """Replace the real Gemini API with a predictable test response."""

    fake_response = SimpleNamespace(
        output_text=json.dumps(categories)
    )

    fake_client = SimpleNamespace(
        interactions=SimpleNamespace(
            create=lambda **kwargs: fake_response
        )
    )

    monkeypatch.setattr(test_agent, "client", fake_client)


def test_star_task_selection(monkeypatch):
    mock_gemini(monkeypatch, ["star"])

    result = test_agent.understand_task("star and unstar an email")

    assert result == ["tests/test_star_email_api.py"]


def test_search_task_selection(monkeypatch):
    mock_gemini(monkeypatch, ["search"])

    result = test_agent.understand_task("search for Google emails")

    assert result == ["tests/test_search_api.py"]


def test_combined_task_selection(monkeypatch):
    mock_gemini(monkeypatch, ["search", "star"])

    result = test_agent.understand_task("search and star an email")

    assert result == [
        "tests/test_search_api.py",
        "tests/test_star_email_api.py"
    ]


def test_duplicate_keywords(monkeypatch):
    mock_gemini(monkeypatch, ["star", "star"])

    result = test_agent.understand_task("star, favorite and star again")

    assert result == ["tests/test_star_email_api.py"]


def test_unrelated_task(monkeypatch):
    mock_gemini(monkeypatch, [])

    result = test_agent.understand_task("check the weather")

    assert result == []


def test_already_word(monkeypatch):
    mock_gemini(monkeypatch, [])

    result = test_agent.understand_task("this is already done")

    assert result == []


def test_unread_task_selection(monkeypatch):
    mock_gemini(monkeypatch, ["read"])

    result = test_agent.understand_task("mark email as unread")

    assert result == ["tests/test_read_unread_api.py"]


def test_archive_intent_without_deleting(monkeypatch):
    mock_gemini(monkeypatch, ["archive"])

    result = test_agent.understand_task(
        "I want to remove an email from my inbox without deleting it"
    )

    assert result == ["tests/test_archive_restore_api.py"]


def test_take_email_out_of_inbox(monkeypatch):
    mock_gemini(monkeypatch, ["archive"])

    result = test_agent.understand_task("take it out of the inbox")

    assert result == ["tests/test_archive_restore_api.py"]
