"""
03 函数进阶：参数、lambda、闭包、装饰器、生成器

运行：python 03_functions.py
这些是阅读项目代码时高频出现的写法
"""

from functools import wraps

# ============ 1. 参数的各种形态 ============
# 可变默认参数的坑：默认值只在函数定义时创建一次
def add_bad(item, bucket=[]):        # 错误示范：所有调用共享同一个列表
    bucket.append(item)
    return bucket

print("1. 可变默认参数的坑:", add_bad("a"), add_bad("b"))   # 第二次会带上第一次的数据

def add_good(item, bucket=None):     # 正确写法：默认用 None，在函数内创建
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print("   正确写法:", add_good("a"), add_good("b"))

# *args 收集位置参数为元组，**kwargs 收集关键字参数为字典
def create_order(order_id: int, *items: str, discount: float = 1.0, **extra: str) -> dict:
    return {
        "id": order_id,
        "items": list(items),
        "discount": discount,
        "extra": extra,
    }

print("   可变参数:", create_order(1, "苹果", "香蕉", discount=0.9, channel="web"))
# 调用时用 * 和 ** 展开序列与字典
args = ("苹果", "香蕉")
kwargs = {"discount": 0.8, "channel": "app"}
print("   展开传参:", create_order(2, *args, **kwargs))

# 单独出现的 * 表示后面的参数只能用关键字传递，避免调用时传错位置
def transfer(from_account: str, *, to_account: str, amount: float) -> str:
    return f"{from_account} -> {to_account}: {amount}"

print("   关键字限定:", transfer("A", to_account="B", amount=100))

# ============ 2. lambda：一次性匿名函数 ============
# PHP 7.4+ 是 fn($x) => $x * 2；Python 是 lambda x: x * 2
double = lambda x: x * 2
print("2. lambda:", double(5))
users = [{"name": "Tom", "age": 20}, {"name": "Jerry", "age": 18}]
print("   按年龄排序:", [u["name"] for u in sorted(users, key=lambda u: u["age"])])
# lambda 只适合简单表达式，复杂逻辑还是写 def

# ============ 3. 闭包 ============
# 内层函数可以读取外层函数的变量；要修改外层变量需要 nonlocal
def make_counter(start: int = 0):
    count = start

    def increment(step: int = 1) -> int:
        nonlocal count
        count += step
        return count

    return increment

counter = make_counter(10)
print("3. 闭包计数器:", counter(), counter(5), counter())

# ============ 4. 装饰器：给函数加通用逻辑，类似 PHP 的中间件/切面 ============
# 装饰器本质是：接收一个函数，返回一个新函数
def log_call(func):
    @wraps(func)                      # 保留原函数的名字和文档字符串
    def wrapper(*args, **kwargs):
        print(f"   [调用] {func.__name__}(args={args}, kwargs={kwargs})")
        result = func(*args, **kwargs)
        print(f"   [返回] {result}")
        return result

    return wrapper

@log_call
def multiply(a: int, b: int) -> int:
    """两数相乘"""
    return a * b

print("4. 装饰器:")
multiply(3, 4)
print("   函数名保留:", multiply.__name__, "| 文档:", multiply.__doc__)

# ============ 5. 生成器：一次产出一个值，适合大数据量和流式处理 ============
# 普通函数用 return 一次返回；生成器用 yield，调用时不会立刻执行函数体
def countdown(n: int):
    while n > 0:
        yield n
        n -= 1

print("5. 生成器:", list(countdown(3)))

# 实用场景：把大列表分批处理，避免一次占用太多内存
def batch(items: list, size: int):
    for start in range(0, len(items), size):
        yield items[start:start + size]

all_ids = list(range(1, 8))
for index, group in enumerate(batch(all_ids, 3), start=1):
    print(f"   第 {index} 批:", group)

# 生成器表达式：把列表推导式的 [] 换成 ()，惰性求值
total = sum(n * n for n in range(1, 5))
print("   生成器表达式求和:", total)

# ============ 6. enumerate 与 zip ============
names = ["Tom", "Jerry", "Lucy"]
ages = [20, 18, 22]
for name, age in zip(names, ages):
    print(f"6. zip: {name} - {age}")
for index, name in enumerate(names, start=1):
    print(f"   enumerate: {index}. {name}")

# ============ 自检 ============
assert add_good("a") == ["a"]
assert create_order(1, "苹果", discount=0.9)["discount"] == 0.9
assert multiply(3, 4) == 12 and multiply.__name__ == "multiply"
assert list(countdown(3)) == [3, 2, 1]
assert list(batch([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
assert total == 30
print("\n03 自检通过")
