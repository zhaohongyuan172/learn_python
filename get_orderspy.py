# import orders as orders1
import json

with open("orders1.json", encoding="utf-8") as file:
	orders = json.load(file)

# count, total, ids = orders1.summrize_unpaid(orders, 10)
# print(count, total, ids)
# unique_ids = list(dict.fromkeys(ids))
# print(unique_ids)  # [201, 202]
# print(ids)
# unique_ids = set(ids)
# print(unique_ids)

# processed_ids = {201, 202, 203}

# print(202 in processed_ids)  # True
# print(204 in processed_ids)  # False

processed_ids = {201, 203}

for order in orders:
    if order["id"] in processed_ids:
        print(f"订单 {order['id']} 已处理")

# orders_by_id = {order["id"]: order for order in orders}

# print(orders_by_id)

amount_by_id = {order["id"]: order["amount"] for order in orders}

print(amount_by_id)