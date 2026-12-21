"""
01 基础语法：写给 PHP 程序员的速通版

运行：python 01_syntax.py
重点：缩进、变量、字符串、条件、循环、函数、真值判断
"""

# ============ 1. 变量与类型 ============
# PHP: $name = "Tom";
# Python: 没有 $，没有分号，类型由值推断
name = "Tom"
age = 18
price = 99.5
is_paid = True          # PHP: true / false；Python: True / False
nothing = None          # PHP: null

print("1. 变量:", name, age, price, is_paid, nothing)
print("   类型:", type(name).__name__, type(age).__name__, type(price).__name__, type(is_paid).__name__)

# 变量只是指向对象的标签，可以随时指向另一种类型
value = 1
value = "现在我是字符串"
print("   动态类型:", value)

# ============ 2. 字符串 ============
# PHP: "你好，" . $name . "，价格：" . $price
# Python: 推荐 f-string，变量直接写进花括号
message = f"你好，{name}，价格：{price:.2f}"
print("2. f-string:", message)

text = "  Hello, Python  "
print("   去空格:", text.strip())
print("   大小写:", text.strip().lower(), "|", text.strip().upper())
print("   替换:", text.strip().replace("Python", "World"))
print("   分割:", "a,b,c".split(","))            # PHP: explode(",", $s)
print("   拼接:", "-".join(["a", "b", "c"]))     # PHP: implode("-", $arr)
print("   长度:", len("hello"))                   # PHP: strlen()
print("   包含:", "Py" in "Python")               # PHP: str_contains()
print("   取字符:", "Python"[0], "Python"[-1])    # 支持负索引，-1 是最后一个
# 注意：字符串不可变，方法都返回新字符串，不会改原值
upper_text = text.strip().upper()
print("   原值未被修改:", repr(text), "->", repr(upper_text))

# ============ 3. 运算符 ============
print("3. 除法:", 7 / 2, "整除:", 7 // 2, "取余:", 7 % 2, "幂:", 2 ** 10)
# / 永远得到浮点数（不像 PHP 的 / 会尽量保持整数）
print("   比较:", 1 == 1.0, "字符串比较:", "10" == 10)   # 不做隐式类型转换
print("   逻辑:", True and False, True or False, not True)  # PHP: && || !
# 拼接数字前先转字符串
print("   数字转字符串:", str(price) + " 元")
# 连续比较是 Python 的特色
print("   连续比较:", 0 <= age <= 100)

# ============ 4. 条件判断 ============
# PHP: if (...) { ... } elseif (...) { ... } else { ... }
# Python: 用冒号和缩进表示代码块，没有大括号
score = 85
if score >= 90:
    level = "A"
elif score >= 80:
    level = "B"
else:
    level = "C"
print("4. 条件:", score, "->", level)

# 真值判断：None、0、0.0、""、[]、{}、set() 都视为 False
items = []
if not items:
    print("   空列表在 if 中为假（PHP 中空数组也为假）")

# 成员判断
role = "admin"
if role in ("admin", "operator"):
    print("   角色有权限")

# 三元表达式：PHP 是 $a ? $b : $c，Python 是 b if a else c
label = "已支付" if is_paid else "未支付"
print("   三元表达式:", label)

# match 类似 PHP 8 的 match，比一串 if/elif 清晰
status = "paid"
status_text = {
    "paid": "已支付",
    "unpaid": "待支付",
    "cancelled": "已取消",
}.get(status, "未知状态")
print("   dict 映射状态:", status_text)

command = "add"
match command:
    case "add":
        action = "新增"
    case "del" | "remove":
        action = "删除"
    case _:
        action = "其他"
print("   match 语句:", action)

# ============ 5. 循环 ============
# PHP: foreach ($orders as $order) { ... }
orders = ["订单A", "订单B", "订单C"]
for order in orders:
    print("5. 遍历:", order)

# 需要下标时用 enumerate，不用手写计数器
for index, order in enumerate(orders, start=1):
    print(f"   {index}. {order}")

# range 生成整数序列，左闭右开：range(1, 4) 是 1, 2, 3
total = 0
for number in range(1, 4):
    total += number
print("   range 求和:", total)

# while 与 PHP 基本一致
count = 3
while count > 0:
    count -= 1
print("   while 结束:", count)

# break 和 continue 用法相同
for number in range(1, 10):
    if number % 2 == 0:
        continue
    if number > 5:
        break
    print("   奇数:", number)

# ============ 6. 函数 ============
# PHP: function add($a, $b) { return $a + $b; }
# Python: def 定义，冒号 + 缩进，建议写类型注解
def add(a: int, b: int) -> int:
    return a + b

print("6. 函数:", add(2, 3))
print("   关键字参数:", add(b=10, a=1))   # 调用时按名字传参，顺序无所谓

def build_user(name: str, age: int = 18) -> dict:
    return {"name": name, "age": age}

print("   默认参数:", build_user("Tom"), build_user("Jerry", 20))

# 函数返回多个值时，本质是返回一个元组，接收时自动解包
def min_max(numbers: list[int]) -> tuple[int, int]:
    return min(numbers), max(numbers)

low, high = min_max([3, 1, 5])
print("   多返回值:", low, high)

# ============ 7. 类型转换与检查 ============
print("7. 转换:", int("42") + 1, float("3.14"), str(100) + "分")
print("   检查类型:", isinstance(age, int), isinstance(price, (int, float)))
# 布尔判断陷阱：字符串 "0" 在 PHP 中为假，在 Python 中非空字符串都是真
print("   bool('0'):", bool("0"), "bool(0):", bool(0), "bool(''):", bool(""))

# ============ 自检 ============
assert add(2, 3) == 5
assert low == 1 and high == 5
assert label == "已支付"
assert [n for n in range(1, 4)] == [1, 2, 3]
print("\n01 自检通过")
