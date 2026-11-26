#!/usr/bin/env python3
"""查一个项目是否已经在 seen-file 里报过或排除过。

用法：
    python3 check_seen.py <seen-file 路径> <要查的关键词>

例子：
    python3 check_seen.py ~/workspace/warmth/seen.md Groq
    python3 check_seen.py ~/workspace/warmth/seen.md neon.com

匹配到就打印命中的行并返回 0，没匹配到打印“未找到”并返回 1。
只做子串匹配，不做任何网络请求，不写任何文件。
"""

import sys


def main() -> int:
    if len(sys.argv) < 3:
        print("用法: python3 check_seen.py <seen-file 路径> <关键词>")
        return 2

    seen_path = sys.argv[1]
    keyword = sys.argv[2].lower()

    try:
        with open(seen_path, encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"未找到去重文件：{seen_path}（当作空处理）")
        return 1

    hits = [line.rstrip("\n") for line in lines if keyword in line.lower()]
    if hits:
        print(f"已在 seen-file 里找到 {len(hits)} 条：")
        for line in hits:
            print(f"  {line}")
        return 0

    print(f"未找到“{sys.argv[2]}”，可以当作新项目核实。")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
