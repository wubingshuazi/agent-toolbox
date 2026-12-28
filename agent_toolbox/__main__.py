# SPDX-FileCopyrightText: 2026 wubingshuazi
# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 wubingshuazi | https://github.com/wubingshuazi/agent-toolbox
# See NOTICE.md for GNU AGPLv3 section 7 terms. No warranty.

"""Offline tool discovery. This entry has no command execution option."""
import argparse
import json
import sys
from .catalog import SAMPLE, load_catalog, register, search


def main(argv=None):
    parser = argparse.ArgumentParser(description="查询和登记工具说明，不执行工具。")
    sub = parser.add_subparsers(dest="action")
    sub.add_parser("demo", help="用六项虚构工具演示")
    for name in ("search", "list", "show", "check"):
        p = sub.add_parser(name)
        p.add_argument("--catalog", default=SAMPLE, help="本地 JSON 清单，默认使用模拟数据")
        if name == "search":
            p.add_argument("query")
            p.add_argument("--limit", type=int, default=3)
        if name == "show":
            p.add_argument("id")
    add = sub.add_parser("register", help="另存为一份全新的 JSON 清单")
    add.add_argument("entry")
    add.add_argument("--catalog", help="可选的旧清单。省略时新建空清单再加入该条目")
    add.add_argument("--output", required=True, help="新文件路径，已存在时拒绝写入")
    args = parser.parse_args(argv)
    try:
        if args.action in (None, "demo"):
            rows = load_catalog()
            print("Agent Toolbox    六个模拟工具 · 离线检索")
            for query in ("画流程图", "读书笔记", "CSV 去重"):
                print("\n查找  " + query)
                for match in search(rows, query):
                    print(f"  {match['name']}  ({match['id']})  {match['reason']}")
            print("\n只查询工具信息，没有安装或运行任何工具。")
            return 0
        if args.action == "register":
            result = {"count": register(args.entry, args.output, args.catalog), "saved": True}
        else:
            rows = load_catalog(args.catalog)
            if args.action == "check":
                result = {"valid": True, "count": len(rows)}
            elif args.action == "search":
                result = search(rows, args.query, args.limit)
            elif args.action == "show":
                result = next((r for r in rows if r["id"] == args.id), None)
                if result is None:
                    raise ValueError("没有这个工具标识")
            else:
                result = rows
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except FileExistsError:
        print("目标已经存在，请使用新的 JSON 文件名。", file=sys.stderr)
    except (ValueError, OSError, RecursionError) as err:
        print(f"未完成。{err}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
