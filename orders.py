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

def main():
	parser = argparse.ArgumentParser()
	parser.add_argument("min_amount", type=int, help="最低订单金额")
	parser.add_argument("--file", default="orders.json", help="订单 JSON 文件路径")
	args = parser.parse_args()

	try:
		with open(args.file, encoding="utf-8") as file:
			orders = json.load(file)
	except FileNotFoundError:
		print("找不到订单文件 orders.json")
	except json.JSONDecodeError as error:
		print(f'{args.file}的json格式有误，第{error.lineno}行，第{error.colno}列')
	else:
		# count, total, ids = summrize_unpaid(orders,args.min_amount)
		# print(f"共{count}个订单，金额共{total}元，订单ID为{ids}")
		# assert summrize_unpaid(orders, 90) == (2, 240, [201, 202])
		# assert summrize_unpaid(orders, 150) == (1, 150, [201])

		if isinstance(orders, list):
			count, total, ids = summrize_unpaid(orders,args.min_amount)
			print(f"共{count}个订单，金额共{total}元，订单ID为{ids}")
			with open("summary.json", "w", encoding="utf-8") as file:
				file.write("[\n")

				for index, order in enumerate(orders):
					if index > 0:
						time.sleep(2)

					line = json.dumps(order, ensure_ascii=False)
					comma = "," if index < len(orders) - 1 else ""
					file.write(f"  {line}{comma}\n")
					file.flush()
				print(f"已写入第 {index + 1} 笔订单，ID 为 {order['id']}", flush=True)

				file.write("]\n")
		else:
			print(f"{args.file}的最外层必须是订单数组")

if __name__ == "__main__":
	main()


