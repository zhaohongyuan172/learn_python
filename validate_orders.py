import json
import sys
from pathlib import Path


def convert_amount(value, number):
    """将整数或整数字符串转换为整数，拒绝其他输入。"""
    # isinstance(值, 类型)：判断这个值是不是某种类型，返回 True 或 False
    if isinstance(value, bool):  # bool 是 int 的子类，需先排除
        # raise：主动抛出（制造）一个错误，程序会立刻停止这一层，交给外面捕获处理
        raise ValueError(f"第 {number} 笔订单金额不能是布尔值")

    if isinstance(value, int):
        return value  # 已经是整数，直接返回

    # float.is_integer()：判断浮点数的小数部分是否为 0，如 3.0 返回 True
    if isinstance(value, float) and value.is_integer():
        return int(value)  # 3.0 -> 3

    if isinstance(value, str):
        # try/except：先“尝试”执行 try 里的代码，出错时跳到 except 里处理，程序不会直接崩溃
        try:
            return int(value.strip())  # strip() 去掉字符串首尾的空格；int() 把字符串转成整数
        except ValueError as error:  # 转换失败时会抛出 ValueError，这里把它接住
            # {value!r} 中的 !r 表示用 repr() 显示原值，能看出是不是字符串，如 '12a'
            raise ValueError(
                f"第 {number} 笔订单金额不是整数：{value!r}"
            ) from error  # from error 表示“这个新错误是由上面那个错误引起的”，保留原始线索

    # 走到这里说明前面的类型判断都没命中，说明类型不支持，直接报错
    # type(value).__name__ 拿到类型名，如 "list"、"NoneType"
    raise ValueError(
        f"第 {number} 笔订单金额类型不支持：{type(value).__name__}"
    )


def validate_order(value, number):
    # dict 是字典类型，这里要求每一项都是 {"id": ..., "amount": ...} 这样的对象
    if not isinstance(value, dict):
        raise ValueError(f"第 {number} 项必须是订单对象")

    # id 和 amount 必须存在
    for field in ("id", "amount"):
        if field not in value:
            raise ValueError(f"第 {number} 笔订单缺少必需字段 {field!r}")

    order_id = value["id"]
    if isinstance(order_id, bool) or not isinstance(order_id, int):
        raise ValueError(f"第 {number} 笔订单的 id 必须是整数")

    amount = convert_amount(value["amount"], number)
    if amount < 0:
        raise ValueError(f"第 {number} 笔订单金额不能小于 0")

    # paid 是可选字段；缺失时默认未支付
    # dict.get(key, 默认值)：有 paid 就用它的值，没有就返回 False，不会报错
    paid = value.get("paid", False)
    if not isinstance(paid, bool):
        raise ValueError(f"第 {number} 笔订单的 paid 必须是 true 或 false")

    return {"id": order_id, "amount": amount, "paid": paid}


def load_orders(path):
    try:
        # with open(...) as ...：打开文件，代码块结束后会自动关闭文件，不用手动 close
        # json.load(file)：把文件里的 JSON 文本读成 Python 对象（这里读成 list）
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError as error:  # 文件不存在时抛出这个错误
        raise ValueError(f"找不到文件：{path}") from error
    except json.JSONDecodeError as error:
        raise ValueError(
            f"JSON 格式错误：第 {error.lineno} 行，第 {error.colno} 列"
        ) from error

    # JSON 顶层必须是数组
    if not isinstance(data, list):
        raise ValueError("JSON 最外层必须是数组（订单列表）")

    orders = []
    errors = []

    # 检查每一项，并收集所有数据错误
    # enumerate(data, start=1)：遍历列表时同时拿到“序号”和“元素”，序号从 1 开始
    for number, item in enumerate(data, start=1):
        try:
            orders.append(validate_order(item, number))
        except ValueError as error:
            errors.append(str(error))

    if errors:
        details = "\n".join(f"- {message}" for message in errors)
        raise ValueError(f"发现输入问题：\n{details}")

    return orders


def main():
    # sys.argv 是命令行参数列表，argv[0] 是脚本名，argv[1] 才是用户传的第一个参数
    # 有传参数就用它当文件路径，没传就默认用 orders1.json
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("orders1.json")

    try:
        orders = load_orders(path)
    except ValueError as error:
        print(f"读取失败：\n{error}")
        return 1

    print(f"校验通过，共 {len(orders)} 笔订单：")
    for order in orders:
        print(order)

    return 0


# 只有直接运行这个文件时 __name__ 才等于 "__main__"；被别的文件 import 时不会执行
if __name__ == "__main__":
    raise SystemExit(main())  # main() 的返回值（0 或 1）作为程序的退出码