"""订单数据模型：使用 dataclass 定义字段，并在创建时校验数据"""

from dataclasses import asdict, dataclass, field
from datetime import datetime


@dataclass
class Order:
    id: int
    customer: str
    amount: float
    paid: bool = False
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

    def __post_init__(self) -> None:
        # 数据校验放在这里，任何构造方式都会经过
        if self.id <= 0:
            raise ValueError(f"订单 id 必须为正整数: {self.id}")
        if not self.customer.strip():
            raise ValueError("客户名称不能为空")
        if self.amount <= 0:
            raise ValueError(f"订单金额必须大于 0: {self.amount}")

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Order":
        if not isinstance(data, dict):
            raise ValueError(f"单条订单必须是对象: {data!r}")
        try:
            order_id = int(data["id"])
            customer = str(data["customer"]).strip()
            amount = float(data["amount"])
            paid = data.get("paid", False)
            if not isinstance(paid, bool):
                raise ValueError(f"paid 必须是布尔值: {paid!r}")
            created_at = str(data["created_at"]) if "created_at" in data else ""
        except KeyError as error:
            raise ValueError(f"订单缺少字段 {error}: {data!r}") from error

        if created_at:
            return cls(order_id, customer, amount, paid, created_at)
        return cls(order_id, customer, amount, paid)
