"""
05 面向对象、dataclass 与类型注解

运行：python 05_oop_typing.py
PHP 对照：class / __construct / $this / extends / interface
Python 对照：class / __init__ / self / 继承 / 类型注解
"""

from dataclasses import asdict, dataclass, field
from datetime import datetime
from enum import Enum
from typing import Callable, Literal, TypedDict

# ============ 1. 普通类 ============
class Order:
    """订单：演示最基本的类写法"""

    tax_rate: float = 0.1            # 类属性，所有实例共享（不要在这里放可变对象）

    def __init__(self, order_id: int, customer: str, amount: float, paid: bool = False):
        self.order_id = order_id     # 实例属性；PHP 里是 $this->order_id
        self.customer = customer
        self.amount = amount
        self.paid = paid

    def pay(self) -> None:
        self.paid = True

    def total(self) -> float:
        return round(self.amount * (1 + self.tax_rate), 2)

    def __str__(self) -> str:        # 类似 PHP 的 __toString()
        status = "已支付" if self.paid else "未支付"
        return f"订单#{self.order_id} {self.customer} 金额={self.amount} {status}"

    def __repr__(self) -> str:       # 调试和容器打印时使用
        return f"Order(order_id={self.order_id}, customer={self.customer!r}, amount={self.amount}, paid={self.paid})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Order):
            return NotImplemented
        return self.order_id == other.order_id


order = Order(1, "张三", 100)
print("1. 普通类:", order)
print("   repr:", repr(order))
print("   含税金额:", order.total())
order.pay()
print("   支付后:", order)

# ============ 2. 继承与方法重写 ============
class VipOrder(Order):
    """VIP 订单：继承 Order，重写税率计算"""

    def __init__(self, order_id: int, customer: str, amount: float, paid: bool = False, discount: float = 0.8):
        super().__init__(order_id, customer, amount, paid)   # 调用父类构造
        self.discount = discount

    def total(self) -> float:
        return round(self.amount * self.discount * (1 + self.tax_rate), 2)

vip = VipOrder(2, "李四", 100)
print("2. 继承:", vip, "VIP 含税金额:", vip.total())
print("   isinstance 判断:", isinstance(vip, Order), isinstance(vip, VipOrder))

# ============ 3. @property：把方法当属性访问，可以在赋值时校验 ============
class Account:
    def __init__(self, balance: float = 0):
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("余额不能为负数")
        self._balance = value

account = Account(100)
account.balance = 80
print("3. property:", account.balance)
try:
    account.balance = -1
except ValueError as error:
    print("   赋值校验:", error)

# ============ 4. @dataclass：数据对象的最佳选择 ============
# 自动生成 __init__ / __repr__ / __eq__，非常适合 DTO、配置、接口数据
@dataclass
class Product:
    id: int
    name: str
    price: float
    tags: list[str] = field(default_factory=list)   # 可变默认值必须用 default_factory
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

p1 = Product(1, "键盘", 199.0)
p1.tags.append("数码")
p2 = Product(1, "键盘", 199.0, tags=["数码"], created_at=p1.created_at)
print("4. dataclass:", p1)
print("   值相等比较:", p1 == p2)                  # 不同对象但字段相同 -> True
print("   转成字典（方便写 JSON）:", asdict(p1))

# frozen=True 表示创建后不可修改，适合配置项、常量
@dataclass(frozen=True)
class DbConfig:
    host: str
    port: int = 3306

config = DbConfig("127.0.0.1")
print("   不可变 dataclass:", config)

# ============ 5. Enum：状态、类型等有限取值 ============
class OrderStatus(str, Enum):        # 继承 str 后可以直接和字符串比较、序列化
    UNPAID = "unpaid"
    PAID = "paid"
    CANCELLED = "cancelled"

status = OrderStatus.PAID
print("5. Enum:", status, status.value, status == "paid")
print("   通过值取枚举:", OrderStatus("unpaid").name)

# ============ 6. 类型注解：现代 Python 项目的标配 ============
# 常用写法：
#   list[int] / dict[str, float] / tuple[int, str] / set[str]
#   str | None 表示可能是 None（老写法 Optional[str]）
#   Callable[[int, int], int] 表示函数类型
#   Literal["asc", "desc"] 限定只能取指定字符串
#   TypedDict 描述固定结构的字典（接口返回、配置）
# 注意：注解不会在运行时强制校验，只用于 IDE 提示和静态检查工具（mypy / pyright）

class OrderDict(TypedDict):
    id: int
    customer: str
    amount: float
    paid: bool

def summarize(orders: list[Order], note: str | None = None) -> dict[str, float | int | str]:
    total = sum(o.amount for o in orders)
    paid_total = sum(o.amount for o in orders if o.paid)
    result: dict[str, float | int | str] = {
        "count": len(orders),
        "total": round(total, 2),
        "paid_total": round(paid_total, 2),
    }
    if note is not None:
        result["note"] = note
    return result

def sort_by(order: OrderDict, key: Literal["amount", "id"], reverse: bool = False) -> float | int:
    return order[key]

sample: OrderDict = {"id": 1, "customer": "张三", "amount": 99.0, "paid": True}
print("6. 类型注解:", summarize([order, vip], note="本月"), sort_by(sample, "amount"))

# 高阶函数类型：接收回调函数
def apply_discount(amount: float, rule: Callable[[float], float]) -> float:
    return rule(amount)

print("   Callable:", apply_discount(100, lambda value: value * 0.9))

# ============ 自检 ============
assert order.total() == 110.0
assert vip.total() == 88.0
assert order == Order(1, "别人", 999)             # 按订单 id 判断相等
assert p1 == p2 and p1.tags == ["数码"]
assert summarize([order, vip])["count"] == 2
assert apply_discount(100, lambda v: v * 0.9) == 90
print("\n05 自检通过")
