
"""
test_history.py

测试历史记录业务
"""

from services import add_record, get_history, delete_history
from repositories import history_repository


def test_initial_history_is_empty(tmp_path, monkeypatch):
    """测试初始历史记录为空"""

    monkeypatch.setattr(
        history_repository,
        "HISTORY_FILE",
        tmp_path / "history.json"
    )

    assert get_history() == []


def test_add_record(tmp_path, monkeypatch):
    """测试添加一条历史记录"""

    monkeypatch.setattr(
        history_repository,
        "HISTORY_FILE",
        tmp_path / "history.json"
    )

    record = add_record(10, 20, "+", 30)

    history = get_history()

    assert len(history) == 1
    assert history[0]["a"] == 10
    assert history[0]["b"] == 20
    assert history[0]["operator"] == "+"
    assert history[0]["result"] == 30
    assert "time" in history[0]


def test_add_multiple_records(tmp_path, monkeypatch):
    """测试连续添加多条记录"""

    monkeypatch.setattr(
        history_repository,
        "HISTORY_FILE",
        tmp_path / "history.json"
    )

    add_record(10, 20, "+", 30)
    add_record(20, 10, "-", 10)
    add_record(5, 5, "*", 25)

    history = get_history()

    assert len(history) == 3


def test_delete_history(tmp_path, monkeypatch):
    """测试清空历史记录"""

    monkeypatch.setattr(
        history_repository,
        "HISTORY_FILE",
        tmp_path / "history.json"
    )

    add_record(10, 20, "+", 30)
    add_record(20, 10, "-", 10)

    delete_history()

    assert get_history() == []
