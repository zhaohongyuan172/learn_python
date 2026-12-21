"""数据访问层：负责从 JSON 文件读取订单、把订单写回文件"""

import json
from pathlib import Path

from .models import Order

# 默认数据文件：08_project/data/orders.json
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "orders.json"


def load_orders(path: Path = DATA_FILE) -> list[Order]:
    if not path.exists():
        raise FileNotFoundError(f"订单文件不存在: {path}")

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"订单文件不是合法 JSON: {path} ({error})") from error

    if not isinstance(raw, list):
        raise ValueError(f"订单文件顶层必须是数组: {path}")

    return [Order.from_dict(item) for item in raw]


def save_orders(orders: list[Order], path: Path = DATA_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps([order.to_dict() for order in orders], ensure_ascii=False, indent=2)
    path.write_text(content + "\n", encoding="utf-8")
