
"""
calculator.py

功能：
1. 接收两个数字和运算符
2. 根据运算符选择对应函数
3. 调用 operations 中的计算函数
4. 返回计算结果
"""

from .operations import add, subtract, multiply, divide


# 运算符与函数之间的映射关系
OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}


def calculate(a: float, b: float, operator: str) -> float:
    """
    执行计算。

    参数：
        a: 第一个数字
        b: 第二个数字
        operator: 运算符

    返回：
        计算结果
    """

    # 检查运算符是否合法
    if operator not in OPERATIONS:
        raise ValueError(f"不支持的运算符：{operator}")

    # 根据运算符找到对应函数
    operation_func = OPERATIONS[operator]

    # 调用函数并获取结果
    result = operation_func(a, b)

    return result
