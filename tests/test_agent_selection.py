
from agent.test_agent import understand_task


def test_star_task_selection():
    result = understand_task("star and unstar an email")

    assert result == ["tests/test_star_email_api.py"]


def test_search_task_selection():
    result = understand_task("search for Google emails")

    assert result == ["tests/test_search_api.py"]


def test_combined_task_selection():
    result = understand_task("search and star an email")

    assert result == [
        "tests/test_star_email_api.py",
        "tests/test_search_api.py"
    ]


def test_duplicate_keywords():
    result = understand_task("star, favorite and star again")

    assert result == ["tests/test_star_email_api.py"]


def test_unrelated_task():
    result = understand_task("check the weather")

    assert result == []


def test_already_word():
    result = understand_task("this is already done")

    assert result == []


def test_unread_task_selection():
    result = understand_task("mark email as unread")

    assert result == ["tests/test_read_unread_api.py"]
def test_archive_intent_without_deleting():
    result = understand_task(
        "I want to remove an email from my inbox without deleting it"
    )

    assert result == ["tests/test_archive_restore_api.py"]


def test_take_email_out_of_inbox():
    result = understand_task("take it out of the inbox")

    assert result == ["tests/test_archive_restore_api.py"]