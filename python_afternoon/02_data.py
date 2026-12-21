"""
02 数据结构：list / tuple / dict / set 与推导式

运行：python 02_data.py
PHP 对照：list 类似索引数组，dict 类似关联数组，set 类似 array_unique 的集合
"""

# ============ 1. list：有序、可变、可重复 ============
# PHP: $orders = ["A", "B", "C"];
orders = ["A", "B", "C"]
print("1. 列表:", orders)
print("   下标:", orders[0], orders[-1])          # 负下标从末尾数
print("   切片:", orders[0:2], orders[1:], orders[::-1])  # 左闭右开；[::-1] 反转

orders.append("D")                # 末尾追加，类似 $arr[] = ...
orders.extend(["E", "F"])         # 批量追加，类似 array_merge
orders.insert(1, "A2")            # 指定位置插入
print("   增:", orders)
orders.remove("A2")               # 按值删除，不存在会抛 ValueError
last = orders.pop()               # 弹出末尾元素
print("   删:", orders, "弹出:", last)

numbers = [5, 2, 8, 1]
numbers.sort()                    # 原地排序
print("   排序:", numbers)
numbers.reverse()
print("   反转:", numbers)
print("   求值:", len(numbers), min(numbers), max(numbers), sum(numbers))
print("   包含:", 8 in numbers)

# 遍历时不要直接删除元素，先构造新列表更安全
clean = [n for n in numbers if n != 2]
print("   过滤:", clean)

# ============ 2. tuple：有序、不可变 ============
# 适合表示一条固定结构的记录，或者函数返回多个值
point = (10, 20)
print("2. 元组:", point, "x=", point[0])
# point[0] = 1  # 报错：元组不可修改

x, y = point                      # 解包
print("   解包:", x, y)
a, b = 1, 2
a, b = b, a                       # 交换变量，不需要临时变量
print("   交换:", a, b)

# 单元素元组必须带逗号，否则只是加了括号的数字
single = (1,)
print("   单元素元组:", single, type(single).__name__)

# ============ 3. dict：键值对，保持插入顺序 ============
# PHP: $user = ["name" => "Tom", "age" => 18];
user = {"name": "Tom", "age": 18, "city": "Shanghai"}
print("3. 字典:", user)
print("   取值:", user["name"])                  # 键不存在会抛 KeyError
print("   get 安全取值:", user.get("email"), user.get("email", "未填写"))
user["email"] = "tom@example.com"               # 新增或覆盖
user.update({"age": 19, "city": "Beijing"})     # 批量更新
print("   增改:", user)
email = user.pop("email")                       # 删除并返回
print("   删除:", email, user)
print("   键存在:", "name" in user, "email" in user)

# 遍历字典
for key, value in user.items():
    print(f"   {key} = {value}")
print("   所有键:", list(user.keys()), "所有值:", list(user.values()))

# setdefault：键不存在时设置默认值并返回，常用于分组统计
groups: dict[str, list[str]] = {}
groups.setdefault("paid", []).append("订单A")
groups.setdefault("paid", []).append("订单B")
groups.setdefault("unpaid", []).append("订单C")
print("   分组:", groups)

# 嵌套结构：接口返回的 JSON 通常就是 dict 和 list 的组合
response = {
    "code": 0,
    "data": {
        "total": 2,
        "items": [
            {"id": 1, "amount": 100},
            {"id": 2, "amount": 200},
        ],
    },
}
items = response["data"]["items"]
print("   嵌套取值:", response["data"]["total"], items[0]["amount"])

# ============ 4. set：无序、不重复 ============
# PHP: array_unique + 集合运算需要自己处理
ids = [1, 2, 2, 3, 3, 3]
unique_ids = set(ids)
print("4. 去重:", unique_ids)
paid_ids = {1, 2}
unpaid_ids = {2, 3}
print("   交集:", paid_ids & unpaid_ids, "并集:", paid_ids | unpaid_ids, "差集:", paid_ids - unpaid_ids)
print("   成员判断 O(1):", 3 in unique_ids)
# 空集合不能写 {}，{} 是空字典
empty_set = set()
print("   空集合:", empty_set, type(empty_set).__name__)

# ============ 5. 推导式：PHP 里的 foreach 拼接常可一行完成 ============
# PHP: $names = []; foreach ($users as $u) { $names[] = $u["name"]; }
users = [
    {"name": "Tom", "amount": 100, "paid": True},
    {"name": "Jerry", "amount": 250, "paid": False},
    {"name": "Lucy", "amount": 80, "paid": True},
]
names = [u["name"] for u in users]
print("5. 列表推导式:", names)
unpaid_names = [u["name"] for u in users if not u["paid"]]
print("   带条件过滤:", unpaid_names)
amount_by_name = {u["name"]: u["amount"] for u in users}
print("   字典推导式:", amount_by_name)
unique_amounts = {u["amount"] for u in users}
print("   集合推导式:", unique_amounts)

# 嵌套循环也能写进推导式，但可读性差时就用普通 for
pairs = [(u["name"], u["paid"]) for u in users if u["amount"] >= 100]
print("   组合结果:", pairs)

# ============ 6. 排序：sorted 返回新列表，sort 原地排序 ============
by_amount = sorted(users, key=lambda u: u["amount"], reverse=True)
print("6. 按金额降序:", [(u["name"], u["amount"]) for u in by_amount])
# key 也可以返回元组，实现多字段排序
by_paid_then_amount = sorted(users, key=lambda u: (u["paid"], u["amount"]))
print("   多字段排序:", [(u["name"], u["paid"], u["amount"]) for u in by_paid_then_amount])

# ============ 7. 引用与拷贝（PHP 程序员最容易踩的坑） ============
# PHP 数组赋值默认是值语义；Python 的可变对象赋值只是多了一个引用
a_list = [1, 2, 3]
b_list = a_list
b_list.append(4)
print("7. 引用共享:", a_list, b_list)      # 两个名字指向同一个列表

c_list = a_list.copy()                    # 浅拷贝
c_list.append(5)
print("   浅拷贝:", a_list, c_list)

nested = {"items": [1, 2]}
shallow = nested.copy()
shallow["items"].append(3)                # 内层列表仍然是共享的
print("   浅拷贝的坑:", nested, shallow)
# 需要完全独立时用 copy.deepcopy(nested)

# ============ 自检 ============
assert orders == ["A", "B", "C", "D", "E"]
assert unpaid_names == ["Jerry"]
assert sum(u["amount"] for u in users) == 430
assert by_amount[0]["name"] == "Jerry"
assert a_list == [1, 2, 3, 4] and c_list == [1, 2, 3, 4, 5]
print("\n02 自检通过")
