"""订单管理示例包：综合练习模块化、dataclass、类型注解、JSON、argparse 与 logging"""

from .models import Order
from .repository import DATA_FILE, load_orders, save_orders
from .service import add_order, filter_unpaid, summarize

__all__ = [
    "Order",
    "DATA_FILE",
    "load_orders",
    "save_orders",
    "add_order",
    "filter_unpaid",
    "summarize",
]
