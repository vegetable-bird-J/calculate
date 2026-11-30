
"""
history_service.py

功能：
1. 创建计算历史记录
2. 保存计算历史记录
3. 获取计算历史记录
4. 清空计算历史记录

职责：
负责历史记录相关业务逻辑。
"""

from datetime import datetime

from repositories import history_repository


def add_record(a, b, operator, result):
    """
    创建并保存一条计算记录。

    参数：
        a: 第一个数字
        b: 第二个数字
        operator: 运算符
        result: 计算结果
    """

    record = {
        "a": a,
        "operator": operator,
        "b": b,
        "result": result,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    history_repository.append_history(record)

    return record


def get_history():
    """
    获取所有历史记录。
    """

    return history_repository.load_history()


def delete_history():
    """
    清空所有历史记录。
    """

    history_repository.clear_history()
