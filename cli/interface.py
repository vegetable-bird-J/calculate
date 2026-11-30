
"""
interface.py

功能：
1. 展示计算器界面
2. 接收用户输入
3. 调用 core 核心业务
4. 展示计算结果
5. 处理用户输入异常
"""

from core import calculate


def show_menu():
    """
    显示计算器菜单
    """

    print("\n" + "=" * 35)
    print("           Python 计算器")
    print("=" * 35)
    print("  +    加法")
    print("  -    减法")
    print("  *    乘法")
    print("  /    除法")
    print("  q    退出程序")
    print("=" * 35)


def get_number(prompt):
    """
    获取用户输入的数字。

    参数：
        prompt: 输入提示语

    返回：
        float 类型的数字
    """

    value = input(prompt)

    return float(value)


def run_cli():
    """
    CLI 主交互循环
    """

    print("欢迎使用 Python 计算器！")

    while True:

        # 1. 显示菜单
        show_menu()

        # 2. 获取运算符
        operator = input("请选择运算方式：").strip()

        # 3. 判断是否退出
        if operator.lower() == "q":
            print("感谢使用，再见！")
            break

        try:

            # 4. 获取两个数字
            a = get_number("请输入第一个数字：")
            b = get_number("请输入第二个数字：")

            # 5. 调用 core 核心业务
            result = calculate(a, b, operator)

            # 6. 显示计算结果
            print("-" * 35)
            print(f"计算表达式：{a} {operator} {b}")
            print(f"计算结果：{result}")
            print("-" * 35)

        except ValueError as e:

            # 7. 处理输入错误和业务异常
            print(f"错误：{e}")

        except Exception as e:

            # 8. 处理其他意外错误
            print(f"发生未知错误：{e}")
