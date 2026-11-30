
"""
history_repository.py

功能：
1. 读取历史记录
2. 保存历史记录
3. 清空历史记录

职责：
只负责数据持久化。
"""

import json
from pathlib import Path


# 获取项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# 历史记录文件路径
HISTORY_FILE = BASE_DIR / "data" / "history.json"


def load_history():
    """
    从 JSON 文件读取历史记录。

    处理情况：
    1. 文件不存在：返回空列表
    2. 文件存在但为空：返回空列表
    3. 文件存在且合法：返回历史记录
    4. 文件内容损坏：抛出明确异常
    """

    # 情况1：文件不存在
    if not HISTORY_FILE.exists():
        return []

    # 情况2：文件存在，但是大小为0
    if HISTORY_FILE.stat().st_size == 0:
        return []

    # 情况3：读取合法 JSON
    try:
        with HISTORY_FILE.open("r", encoding="utf-8") as file:
            history = json.load(file)

    except json.JSONDecodeError as e:
        raise ValueError(
            f"历史记录文件 JSON 格式错误：{HISTORY_FILE}"
        ) from e

    # 检查数据结构
    if not isinstance(history, list):
        raise ValueError("历史记录文件格式错误，预期为列表")

    return history


def save_history(history):
    """
    将历史记录写入 JSON 文件。
    """

    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with HISTORY_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            history,
            file,
            ensure_ascii=False,
            indent=4
        )


def append_history(record):
    """
    追加一条历史记录。
    """

    history = load_history()

    history.append(record)

    save_history(history)


def clear_history():
    """
    清空历史记录。
    """

    save_history([])
