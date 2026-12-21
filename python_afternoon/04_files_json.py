"""
04 文件、JSON、CSV 与异常处理

运行：python 04_files_json.py
项目中最常见的组合：读配置/数据文件 -> 解析 -> 校验 -> 写结果
"""

import csv
import json
import logging
import tempfile
from pathlib import Path

# ============ 1. pathlib：路径操作比字符串拼接更省心 ============
base_dir = Path(__file__).resolve().parent      # 当前脚本所在目录
print("1. 当前脚本目录:", base_dir)
print("   拼接路径:", base_dir / "data" / "orders.json")   # 用 / 拼接，跨平台
print("   文件名:", (base_dir / "04_files_json.py").name)
print("   后缀:", (base_dir / "04_files_json.py").suffix)

# 用临时目录演示读写，避免污染项目目录；实际项目里换成自己的路径即可
with tempfile.TemporaryDirectory() as tmp:
    tmp_dir = Path(tmp)
    json_file = tmp_dir / "orders.json"
    csv_file = tmp_dir / "orders.csv"
    log_file = tmp_dir / "app.log"

    # ============ 2. JSON 读写 ============
    # PHP: json_encode($data, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT)
    orders = [
        {"id": 1, "customer": "张三", "amount": 100.5, "paid": True},
        {"id": 2, "customer": "李四", "amount": 200.0, "paid": False},
    ]
    text = json.dumps(orders, ensure_ascii=False, indent=2)
    json_file.write_text(text, encoding="utf-8")
    print("2. 写入 JSON 文件:", json_file.name)

    # 读取：先读文本再解析，或直接用 open + json.load
    raw = json_file.read_text(encoding="utf-8")
    loaded = json.loads(raw)                       # 字符串 -> Python 对象
    print("   读取 JSON:", loaded[0]["customer"], loaded[1]["amount"])
    with json_file.open("r", encoding="utf-8") as file:   # 文件对象 -> Python 对象
        loaded_by_load = json.load(file)
    assert loaded == loaded_by_load

    # ============ 3. 普通文本文件与 CSV ============
    # 写文本：with 结束时自动关闭文件，即使中间抛异常也会关
    note_file = tmp_dir / "note.txt"
    with note_file.open("w", encoding="utf-8") as file:
        file.write("第一行\n")
        file.write("第二行\n")
    with note_file.open("r", encoding="utf-8") as file:
        for line in file:
            print("3. 逐行读取:", line.strip())

    # CSV：项目里导出报表、导入数据常用 DictReader / DictWriter
    with csv_file.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["id", "customer", "amount"])
        writer.writeheader()
        for order in orders:
            writer.writerow({"id": order["id"], "customer": order["customer"], "amount": order["amount"]})

    with csv_file.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    print("   CSV 读取:", rows[0]["customer"], rows[0]["amount"], "(注意值都是字符串)")

    # ============ 4. 异常处理 ============
    # PHP: try { ... } catch (Exception $e) { ... } finally { ... }
    # Python: 只捕获预期内的具体异常，不要裸写 except:
    def load_orders(path: Path) -> list[dict]:
        if not path.exists():
            raise FileNotFoundError(f"文件不存在: {path}")
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise ValueError(f"JSON 格式错误: {error}") from error
        if not isinstance(data, list):
            raise ValueError("订单文件顶层必须是数组")
        return data

    # try / except / else / finally 的完整形态
    try:
        result = load_orders(json_file)
    except FileNotFoundError as error:
        print("4. 捕获文件不存在:", error)
    except ValueError as error:
        print("4. 捕获数据错误:", error)
    else:
        print("4. 解析成功，订单数:", len(result))     # 没有异常才执行
    finally:
        print("   无论成功失败都会执行 finally")

    # 故意触发异常，观察错误信息
    broken_file = tmp_dir / "broken.json"
    broken_file.write_text("{bad json", encoding="utf-8")
    try:
        load_orders(broken_file)
    except ValueError as error:
        print("   捕获损坏 JSON:", error)

    # 自定义异常：继承 Exception，给业务错误一个明确的类型
    class DuplicateOrderError(Exception):
        pass

    def add_order(existing: list[dict], order: dict) -> None:
        if any(item["id"] == order["id"] for item in existing):
            raise DuplicateOrderError(f"订单 id 重复: {order['id']}")
        existing.append(order)

    try:
        add_order(orders, {"id": 1, "customer": "王五", "amount": 50})
    except DuplicateOrderError as error:
        print("   自定义异常:", error)

    # ============ 5. logging：项目里不要到处 print ============
    # basicConfig 一般只在程序入口配置一次，其他模块用 logging.getLogger(__name__)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        filename=log_file,
        encoding="utf-8",
    )
    logger = logging.getLogger("lesson04")
    logger.info("开始处理 %d 条订单", len(orders))
    logger.warning("订单 %d 尚未支付", 2)
    logger.error("演示一条错误日志")
    print("5. 日志已写入:", log_file.read_text(encoding="utf-8").splitlines()[0])
    # 重新配置回控制台输出，方便后续脚本使用
    logging.basicConfig(level=logging.WARNING, force=True)

# ============ 自检 ============
assert loaded[0] == {"id": 1, "customer": "张三", "amount": 100.5, "paid": True}
assert rows[1]["customer"] == "李四"
print("\n04 自检通过")
