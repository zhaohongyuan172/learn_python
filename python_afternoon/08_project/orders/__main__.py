"""命令行入口：在 08_project 目录下执行 python -m orders <命令>

用法：
    python -m orders list
    python -m orders list --unpaid
    python -m orders summary
    python -m orders add --id 1004 --customer 王五 --amount 199.5 --paid
    python -m orders --file other.json summary
"""

import argparse
import logging
import sys
from pathlib import Path

from .models import Order
from .repository import DATA_FILE, load_orders, save_orders
from .service import add_order, filter_unpaid, summarize

logger = logging.getLogger("orders")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="orders", description="订单管理小工具")
    parser.add_argument("--file", type=Path, default=DATA_FILE, help="订单 JSON 文件路径")
    parser.add_argument("-v", "--verbose", action="store_true", help="输出调试日志")

    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser("list", help="列出订单")
    list_parser.add_argument("--unpaid", action="store_true", help="只显示未支付订单")

    subparsers.add_parser("summary", help="按客户汇总金额")

    add_parser = subparsers.add_parser("add", help="新增订单")
    add_parser.add_argument("--id", type=int, required=True, help="订单 id")
    add_parser.add_argument("--customer", required=True, help="客户名称")
    add_parser.add_argument("--amount", type=float, required=True, help="订单金额")
    add_parser.add_argument("--paid", action="store_true", help="标记为已支付")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(name)s: %(message)s",
    )

    try:
        orders = load_orders(args.file)

        if args.command == "list":
            target = filter_unpaid(orders) if args.unpaid else orders
            if not target:
                print("没有符合条件的订单")
                return 0
            for order in target:
                status = "已支付" if order.paid else "未支付"
                print(f"#{order.id}  {order.customer}  {order.amount:.2f} 元  {status}  {order.created_at}")
            return 0

        if args.command == "summary":
            result = summarize(orders)
            print(f"订单总数: {result['count']}（已支付 {result['paid_count']}，未支付 {result['unpaid_count']}）")
            print(f"总金额: {result['total_amount']:.2f}，已收: {result['paid_amount']:.2f}，待收: {result['unpaid_amount']:.2f}")
            print("按客户汇总:")
            for customer, amount in result["by_customer"].items():
                print(f"  {customer}: {amount:.2f}")
            return 0

        if args.command == "add":
            order = Order(id=args.id, customer=args.customer, amount=args.amount, paid=args.paid)
            add_order(orders, order)
            save_orders(orders, args.file)
            logger.info("已新增订单 #%d，当前共 %d 条", order.id, len(orders))
            return 0

    except (ValueError, OSError) as error:
        logger.error("执行失败: %s", error)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
