
"""
http_client_demo.py

模拟浏览器发送 HTTP 请求。
"""

import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


def calculate_request(a, b, operator):

    url = "http://127.0.0.1:8000/api/calculate"

    # 准备请求数据
    data = {
        "a": a,
        "b": b,
        "operator": operator
    }

    # 转换成 JSON 字节
    body = json.dumps(data).encode("utf-8")

    # 创建 HTTP 请求
    request = Request(
        url=url,
        data=body,
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:

        # 发送请求，接收响应
        with urlopen(request) as response:

            print("HTTP 状态码：", response.status)

            result = json.loads(
                response.read().decode("utf-8")
            )

            print("服务器返回：", result)

    except HTTPError as e:

        print("HTTP 错误：", e.code)
        print(e.read().decode("utf-8"))

    except URLError as e:

        print("连接服务器失败：", e.reason)


if __name__ == "__main__":

    calculate_request(10, 20, "+")
