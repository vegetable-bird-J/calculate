
"""
interface.py

功能：
1. 展示计算器菜单
2. 接收用户输入
3. 调用 core 计算业务
4. 调用 services 历史记录业务
5. 展示计算结果和历史记录
"""

from core import calculate

from services import (
    add_record,
    get_history,
    delete_history
)


def show_menu():
    """
    显示主菜单
    """

    print("\n" + "=" * 40)
    print("           Python 计算器")
    print("=" * 40)
    print("  1. 进行计算")
    print("  2. 查看历史记录")
    print("  3. 清空历史记录")
    print("  0. 退出程序")
    print("=" * 40)


def get_number(prompt):
    """
    获取用户输入的数字
    """

    value = input(prompt)

    return float(value)


def calculate_menu():
    """
    计算功能
    """

    print("\n========== 开始计算 ==========")

    operator = input("请输入运算符 (+ - * /)：").strip()

    a = get_number("请输入第一个数字：")
    b = get_number("请输入第二个数字：")

    # 调用 core 核心业务
    result = calculate(a, b, operator)

    print("\n---------- 计算结果 ----------")
    print(f"计算表达式：{a} {operator} {b}")
    print(f"计算结果：{result}")
    print("------------------------------")

    # 计算成功后保存历史记录
    add_record(a, b, operator, result)

    print("计算记录已保存！")


def show_history():
    """
    查看历史记录
    """

    history = get_history()

    print("\n========== 历史记录 ==========")

    if not history:
        print("暂无历史记录")
        return

    for index, record in enumerate(history, start=1):

        print(f"\n第 {index} 条记录")
        print(f"时间：{record['time']}")
        print(
            f"表达式：{record['a']} "
            f"{record['operator']} "
            f"{record['b']}"
        )
        print(f"结果：{record['result']}")

    print("\n==============================")


def clear_history_menu():
    """
    清空历史记录
    """

    history = get_history()

    if not history:
        print("\n当前没有历史记录，无需清空")
        return

    confirm = input("确定要清空所有历史记录吗？(y/n)：").strip().lower()

    if confirm == "y":

        delete_history()

        print("历史记录已清空！")

    else:

        print("已取消清空操作")


def run_cli():
    """
    CLI 主交互循环
    """

    print("欢迎使用 Python 计算器！")

    while True:

        show_menu()

        choice = input("请选择功能：").strip()

        if choice == "0":

            print("感谢使用，再见！")
            break

        elif choice == "1":

            try:
                calculate_menu()

            except ValueError as e:
                print(f"\n输入或计算错误：{e}")

            except Exception as e:
                print(f"\n计算过程中发生错误：{e}")

        elif choice == "2":

            try:
                show_history()

            except Exception as e:
                print(f"\n读取历史记录失败：{e}")

        elif choice == "3":

            try:
                clear_history_menu()

            except Exception as e:
                print(f"\n清空历史记录失败：{e}")

        else:

            print("无效选项，请重新输入！")
