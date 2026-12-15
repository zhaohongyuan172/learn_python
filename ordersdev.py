import json
import argparse
import time
def summrize_unpaid(orders, min_amount):

	matched_orders = [
		order
		for order in orders
		if not order.get("paid", False) and order["amount"] >= min_amount
	]

	# sorted_orders = sorted(matched_orders, key=lambda order: order["id"], reverse=True)
	# ids = [order["id"] for order in sorted_orders]
	count = len(matched_orders)
	total = sum(order["amount"] for order in matched_orders)
	ids = [order["id"] for order in matched_orders]
	
	return count, total, ids



# has_unpaid = any(not order.get("paid",False) for order in orders)

# all_have_ids = all("paid" in order for order in orders)
# print(has_unpaid, all_have_ids)

# names = ["订单 A", "订单 B"]
# amounts = [150, 90]

# for name, amount in zip(names, amounts):
# 	print(name, amount)

def find_orders(orders, min_amount=0, *, unpaid_only=True):
    return [
        order for order in orders
        if order["amount"] >= min_amount
        and (not unpaid_only or not order.get("paid", False))
    ]

with open("orders1.json", encoding="utf-8") as file:
    orders = json.load(file)

matched_orders = find_orders(orders, 100, unpaid_only=False)
print(matched_orders)

def add_order(order, orders=None):
    if orders is None:
        orders = []
    orders.append(order)
    return orders



