"""
07 标准库与第三方库：项目里最常用的几个

运行：python 07_stdlib.py
包含：datetime / re / collections / itertools / uuid / hashlib / sqlite3 / requests
"""

import hashlib
import json
import re
import sqlite3
import threading
import uuid
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from itertools import chain, groupby

import requests

# ============ 1. datetime：时间处理 ============
now = datetime.now()
print("1. 当前时间:", now.strftime("%Y-%m-%d %H:%M:%S"))
# PHP: DateTime::createFromFormat("Y-m-d H:i:s", $s)
created = datetime.strptime("2026-12-21 09:30:00", "%Y-%m-%d %H:%M:%S")
deadline = created + timedelta(days=7, hours=2)
print("   解析与计算:", created.date(), "-> 截止:", deadline.strftime("%Y-%m-%d %H:%M"))
print("   时间差:", (deadline - created).total_seconds(), "秒")
# 项目里存时间建议用 ISO 格式字符串：now.isoformat(timespec="seconds")

# ============ 2. re：正则表达式 ============
log_line = "2026-12-21 10:20:30 [ERROR] order=10086 amount=199.50"
pattern = re.compile(r"^(?P<date>\d{4}-\d{2}-\d{2}) .*\[(?P<level>\w+)\] order=(?P<order_id>\d+) amount=(?P<amount>[\d.]+)$")
match = pattern.match(log_line)
if match:
    print("2. 正则命名分组:", match.groupdict())

print("   查找全部数字:", re.findall(r"\d+", "a1b22c333"))
print("   替换:", re.sub(r"\s+", " ", "多个   空格   合并"))
print("   是否匹配:", bool(re.search(r"^1[3-9]\d{9}$", "13800138000")))

# ============ 3. collections：计数与分组 ============
words = ["paid", "unpaid", "paid", "paid", "cancelled", "unpaid"]
counter = Counter(words)
print("3. Counter 计数:", counter, "出现最多:", counter.most_common(1))

# defaultdict：访问不存在的键时自动创建默认值，省去 if key not in ...
orders = [
    {"customer": "张三", "amount": 100},
    {"customer": "李四", "amount": 200},
    {"customer": "张三", "amount": 50},
]
totals: defaultdict[str, int] = defaultdict(int)
for order in orders:
    totals[order["customer"]] += order["amount"]
print("   defaultdict 汇总:", dict(totals))

# ============ 4. itertools：处理迭代器的小工具 ============
print("4. chain 拼接:", list(chain([1, 2], [3, 4])))
# groupby 之前必须先按同一个 key 排序
records = [("paid", 100), ("paid", 200), ("unpaid", 50)]
for key, group in groupby(sorted(records), key=lambda item: item[0]):
    print(f"   groupby {key}:", [amount for _, amount in group])

# ============ 5. uuid / hashlib：生成唯一标识与摘要 ============
print("5. uuid4:", uuid.uuid4())
# 密码不要直接用 md5/sha256 存，应使用 bcrypt / argon2 等慢哈希（如 passlib、bcrypt 库）
# 这里演示文件校验和、接口签名中常见的 sha256
digest = hashlib.sha256("hello python".encode("utf-8")).hexdigest()
print("   sha256:", digest)

# ============ 6. sqlite3：无需安装数据库的轻量存储 ============
# 项目里常用来做本地缓存、小工具数据存储；正式项目多用 MySQL/PostgreSQL + ORM
conn = sqlite3.connect(":memory:")     # :memory: 表示内存数据库，不会生成文件
conn.row_factory = sqlite3.Row         # 查询结果可以按列名访问
with conn:                             # with 块结束自动 commit，异常时 rollback
    conn.execute("""
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            customer TEXT NOT NULL,
            amount REAL NOT NULL,
            paid INTEGER NOT NULL DEFAULT 0
        )
    """)
    # 永远使用占位符 ? 传参，不要用字符串拼接 SQL（防止 SQL 注入）
    conn.executemany(
        "INSERT INTO orders (id, customer, amount, paid) VALUES (?, ?, ?, ?)",
        [(1, "张三", 100.5, 1), (2, "李四", 200.0, 0), (3, "王五", 80.0, 0)],
    )

rows = conn.execute("SELECT id, customer, amount FROM orders WHERE paid = ?", (0,)).fetchall()
print("6. sqlite 查询:", [(row["id"], row["customer"], row["amount"]) for row in rows])
row = conn.execute("SELECT COUNT(*) AS cnt, SUM(amount) AS total FROM orders").fetchone()
print("   聚合查询:", dict(row))
conn.close()

# ============ 7. requests：调用 HTTP 接口 ============
# 第三方库，需要 pip install requests；项目里调用外部 API 最常用
# 这里启动一个本地临时 HTTP 服务，保证示例离线也能运行
class DemoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"code": 0, "data": {"name": "Tom", "path": self.path}}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):     # 关闭请求日志，避免刷屏
        pass

server = HTTPServer(("127.0.0.1", 0), DemoHandler)   # 端口传 0 由系统分配空闲端口
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()

try:
    response = requests.get(
        f"http://127.0.0.1:{port}/api/user",
        params={"id": 1},             # 自动拼接为 ?id=1
        headers={"Accept": "application/json"},
        timeout=5,                    # 必须设置超时，避免请求卡死
    )
    response.raise_for_status()       # 4xx/5xx 抛出 HTTPError
    payload = response.json()         # 等价于 json.loads(response.text)
    print("7. requests 状态码:", response.status_code, "返回:", payload)

    # POST JSON 的常用写法（服务端未实现 POST，这里只展示参数格式）
    # requests.post(url, json={"id": 1}, timeout=5).json()
finally:
    server.shutdown()
    server.server_close()

# ============ 自检 ============
assert (deadline - created).days == 7
assert re.findall(r"\d+", "a1b22") == ["1", "22"]
assert counter["paid"] == 3
assert totals["张三"] == 150
assert rows[0]["customer"] == "李四"
assert payload["data"]["path"] == "/api/user?id=1"
print("\n07 自检通过")
