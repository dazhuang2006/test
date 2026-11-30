"""一个极小的购物车页面，只用标准库，不依赖第三方包。

启动：python app.py
访问：http://127.0.0.1:8011
"""

from http.server import BaseHTTPRequestHandler, HTTPServer

ITEMS = [
    {"name": "苹果", "qty": 2},
    {"name": "香蕉", "qty": 3},
    {"name": "橙子", "qty": 1},
]


def render_page() -> str:
    """渲染首页。页面上要显示"共 N 件"，N 是所有商品的数量之和。"""
    total = sum(item["qty"] for item in ITEMS)
    return f"""<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><title>购物车</title></head>
<body>
  <h1>购物车</h1>
  <p id="count">共 {total} 件</p>
  <ul>
    {"".join(f'<li>{i["name"]} × {i["qty"]}</li>' for i in ITEMS)}
  </ul>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = render_page().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass          # 不要往 stderr 刷访问日志


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8011), Handler).serve_forever()
