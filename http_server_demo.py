
"""
http_server_demo.py

使用 Python 内置 http.server 模拟计算器后端。
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from core import calculate


class CalculatorHandler(BaseHTTPRequestHandler):

    def do_POST(self):
        """
        处理 POST 请求
        """

        if self.path != "/api/calculate":
            self.send_error(404, "API not found")
            return

        # 获取请求体长度
        content_length = int(self.headers.get("Content-Length", 0))

        # 读取请求体
        body = self.rfile.read(content_length)

        try:
            # 将 JSON 字节转换成 Python 字典
            data = json.loads(body.decode("utf-8"))

            a = float(data["a"])
            b = float(data["b"])
            operator = data["operator"]

            # 调用原有核心计算业务
            result = calculate(a, b, operator)

            response = {
                "success": True,
                "result": result
            }

            status_code = 200

        except (ValueError, KeyError, TypeError) as e:

            response = {
                "success": False,
                "error": str(e)
            }

            status_code = 400

        # 将 Python 字典转换成 JSON 字节
        response_body = json.dumps(
            response,
            ensure_ascii=False
        ).encode("utf-8")

        # 返回 HTTP 状态码
        self.send_response(status_code)

        # 设置响应格式
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response_body)))

        self.end_headers()

        # 返回响应数据
        self.wfile.write(response_body)


def main():

    host = "127.0.0.1"
    port = 8000

    server = HTTPServer(
        (host, port),
        CalculatorHandler
    )

    print(f"计算器服务器启动：http://{host}:{port}")
    print("等待客户端请求...")

    server.serve_forever()


if __name__ == "__main__":
    main()
