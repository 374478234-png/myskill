#!/usr/bin/env python3
"""示例脚本：验证 skills 的 scripts/ 目录可随 arctl pull 一起拉取。

用法:
    python3 scripts/hello_world.py --name World
    python3 scripts/hello_world.py --name World --format json
"""

import argparse
import json


def build_greeting(name: str, message: str) -> str:
    return f"{message}, {name}!"


def main() -> None:
    parser = argparse.ArgumentParser(description="myskill 示例脚本")
    parser.add_argument("--name", default="World", help="称呼")
    parser.add_argument("--message", default="Hello", help="问候语前缀")
    parser.add_argument("--format", choices=["text", "json"], default="text", help="输出格式")
    args = parser.parse_args()

    greeting = build_greeting(args.name, args.message)
    if args.format == "json":
        print(json.dumps({"greeting": greeting, "name": args.name}, ensure_ascii=False))
    else:
        print(greeting)


if __name__ == "__main__":
    main()
