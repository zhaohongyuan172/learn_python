"""业务逻辑层：统计、筛选、新增订单，不关心数据存到哪里"""

from collections import defaultdict

from .models import Order


def summarize(orders: list[Order]) -> dict:
    """按订单总数、金额和客户维度汇总"""
    paid_orders = [order for order in orders if order.paid]
    by_customer: defaultdict[str, float] = defaultdict(float)
    for order in orders:
        by_customer[order.customer] += order.amount

    return {
        "count": len(orders),
        "paid_count": len(paid_orders),
        "unpaid_count": len(orders) - len(paid_orders),
        "total_amount": round(sum(order.amount for order in orders), 2),
        "paid_amount": round(sum(order.amount for order in paid_orders), 2),
        "unpaid_amount": round(sum(order.amount for order in orders if not order.paid), 2),
        "by_customer": {
            customer: round(amount, 2)
            for customer, amount in sorted(by_customer.items(), key=lambda item: item[1], reverse=True)
        },
    }


def filter_unpaid(orders: list[Order]) -> list[Order]:
    return [order for order in orders if not order.paid]


def add_order(orders: list[Order], order: Order) -> None:
    if any(existing.id == order.id for existing in orders):
        raise ValueError(f"订单 id 重复: {order.id}")
    orders.append(order)
