"""
09 MySQL 项目示例：查询 blog_post 并提供 API 与页面

运行：python app.py
访问：http://127.0.0.1:5000
接口：GET http://127.0.0.1:5000/api/blog_posts
"""

from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

import pymysql
from pymysql.cursors import DictCursor
from flask import Flask, jsonify, send_from_directory

BASE_DIR = Path(__file__).resolve().parent

# 数据库连接配置（本地 MySQL8）
DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "root",
    "database": "goblog",
    "charset": "utf8mb4",
    "cursorclass": DictCursor,
}

app = Flask(__name__)
app.json.ensure_ascii = False


def to_json_value(value):
    """把 MySQL 返回的 datetime/Decimal 等类型转成可 JSON 序列化的值"""
    if isinstance(value, (datetime, date)):
        return value.strftime("%Y-%m-%d %H:%M:%S")
    if isinstance(value, Decimal):
        return float(value)
    return value


def query_all(sql: str, params: tuple = ()) -> list[dict]:
    """执行查询并返回字典列表，连接用完即关"""
    conn = pymysql.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            rows = cursor.fetchall()
    finally:
        conn.close()
    return [{key: to_json_value(value) for key, value in row.items()} for row in rows]


@app.get("/")
def index():
    """返回前端页面"""
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/api/blog_posts")
def list_blog_posts():
    """查询 blog_post 的所有数据"""
    try:
        rows = query_all("SELECT * FROM blog_post ORDER BY pid ASC")
    except pymysql.MySQLError as error:
        return jsonify({"code": 1, "message": f"查询失败: {error}"}), 500
    return jsonify({"code": 0, "total": len(rows), "data": rows})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
