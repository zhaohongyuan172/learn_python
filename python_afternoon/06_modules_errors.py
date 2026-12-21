"""
06 模块、包、命令行参数、日志与环境变量

运行：python 06_modules_errors.py
项目工程化必备：把代码拆成模块，通过入口统一调用
"""

import argparse
import logging
import os
import sys

# ============ 1. 模块导入 ============
# 一个 .py 文件就是一个模块，文件名（去掉 .py）就是模块名
import math                           # 导入整个模块，用 math.sqrt 访问
from datetime import datetime         # 导入模块中的名字
from pathlib import Path as FilePath  # 起别名，避免和其他名字冲突
from urllib.parse import urlencode

print("1. 模块:", math.sqrt(16), datetime(2026, 1, 1).date(), FilePath("a/b.txt").name)
print("   URL 拼接:", urlencode({"page": 2, "keyword": "python"}))

# 导入自己的模块时，Python 会按 sys.path 的顺序查找
# 项目里常见结构：
#   project/
#     main.py            <- 入口，写 if __name__ == "__main__"
#     app/
#       __init__.py      <- 标记这是一个包（3.3+ 可以省略，但项目里建议保留）
#       models.py
#       service.py       <- 包内用相对导入：from .models import Order
#   运行入口：python main.py 或 python -m app
print("   当前模块名:", __name__)
print("   脚本目录在 sys.path 中:", str(FilePath(__file__).resolve().parent) in sys.path)

# 注意：在包内部不要写 from app.xxx 这种硬编码，使用相对导入 . 或 .. 更稳
# 也不要把自己的模块命名为 random.py、json.py 等，会覆盖标准库

# ============ 2. if __name__ == "__main__"：入口保护 ============
# 直接运行本文件时 __name__ 是 "__main__"；被其他文件 import 时 __name__ 是模块名
# 作用：被导入时不执行测试/启动逻辑，只有直接运行时才执行
def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)      # 传入 argv 方便测试；不传则读取 sys.argv[1:]

    # 配置日志：项目里通常在入口配置一次，其他模块只拿 logger 使用
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    logger = logging.getLogger("lesson06")

    # 环境变量：适合放数据库地址、密钥、运行环境等，不要写死在代码里
    env = os.getenv("APP_ENV", "dev")
    logger.info("当前环境: %s，用户: %s", env, args.name)
    logger.debug("调试信息：count=%d", args.count)

    for index in range(args.count):
        logger.info("生成问候 %d: 你好, %s", index + 1, args.name)

    if args.fail:
        logger.error("触发了 --fail 参数，准备返回非零退出码")
        return 1
    return 0

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="演示命令行参数解析")
    parser.add_argument("--name", default="World", help="问候对象，默认 World")
    parser.add_argument("--count", type=int, default=2, help="生成几条问候")
    parser.add_argument("--verbose", "-v", action="store_true", help="输出调试日志")
    parser.add_argument("--fail", action="store_true", help="演示返回非零退出码")
    return parser

# ============ 3. 项目环境：venv 与 pip（命令速查，不在代码里执行） ============
# 创建虚拟环境（每个项目一个，避免污染全局包）：
#   python -m venv .venv
# 激活（Windows PowerShell）：
#   .\.venv\Scripts\Activate.ps1
# 安装依赖（使用清华源）：
#   pip install -i https://pypi.tuna.tsinghua.edu.cn/simple requests
# 导出与安装依赖清单：
#   pip freeze > requirements.txt
#   pip install -r requirements.txt
# 运行模块：
#   python -m app

if __name__ == "__main__":
    # 演示调用：传入固定参数，避免依赖命令行输入
    exit_code = main(["--name", "Python", "--count", "2", "--verbose"])
    print("3. main 返回码:", exit_code)
    print("   命令行退出码示例: sys.exit(exit_code)")
    sys.exit(exit_code)
