
"""
operations.py

功能：
1. 加法
2. 减法
3. 乘法
4. 除法

这里只负责具体数学运算，不涉及用户交互。
"""


def add(a: float, b: float) -> float:
    """加法"""
    return a + b


def subtract(a: float, b: float) -> float:
    """减法"""
    return a - b


def multiply(a: float, b: float) -> float:
    """乘法"""
    return a * b


def divide(a: float, b: float) -> float:
    """除法"""
    if b == 0:
        raise ValueError("除数不能为 0")

    return a / b
