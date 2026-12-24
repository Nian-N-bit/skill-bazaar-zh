#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查 data/skills.yaml 中 url 的死链（零依赖，仅标准库，可选运行）

用法：
    python3 scripts/check_links.py              # 全量检查（带限速）
    python3 scripts/check_links.py --limit 20   # 只查前 20 条，先试水
    python3 scripts/check_links.py --delay 1.0  # 每条间隔 1 秒（默认 0.5）
    python3 scripts/check_links.py --strict     # 有死链时退出码为 1（CI 用）

说明：先发 HEAD 请求；对方不支持 HEAD（403/405/501）时改发带 Range 的 GET。
404/410 记为死链；超时/连接失败记为「无法确认」，不误报为死链——
连续多日无法确认或确认为 404 的条目再人工下架。
"""

from __future__ import annotations

import argparse
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cli"))

from bazaar import load_skills  # noqa: E402

UA = "skill-bazaar-zh link checker (+https://github.com/Nian-N-bit/skill-bazaar-zh)"


def check(url: str, timeout: float) -> tuple[str, str]:
    """返回 (状态, 说明)：ok / dead / unknown。"""
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method,
                                     headers={"User-Agent": UA})
        if method == "GET":
            req.add_header("Range", "bytes=0-0")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return "ok", str(resp.status)
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                return "dead", str(e.code)
            if method == "HEAD" and e.code in (403, 405, 501):
                continue  # 对方不吃 HEAD，换 GET 再试
            if e.code in (401, 403, 429):
                return "unknown", f"{e.code}（可能被限流/需登录）"
            return "unknown", str(e.code)
        except Exception as e:  # 超时、DNS、TLS 等：无法确认，不算死链
            return "unknown", f"{type(e).__name__}: {e}"
    return "unknown", "HEAD/GET 均无响应"


def main() -> int:
    ap = argparse.ArgumentParser(description="检查条目 url 死链")
    ap.add_argument("--limit", type=int, default=0, help="最多检查 N 条（0=全部）")
    ap.add_argument("--delay", type=float, default=0.5,
                    help="每条请求间隔秒数（限速，默认 0.5）")
    ap.add_argument("--timeout", type=float, default=10.0, help="单条超时秒数")
    ap.add_argument("--strict", action="store_true", help="有死链时退出码为 1")
    args = ap.parse_args()

    skills = [s for s in load_skills(ROOT) if s["url"]]
    if not skills:
        print("没有可检查的条目：data/skills.yaml 不存在/为空，或条目都没填 url。")
        return 0
    if args.limit:
        skills = skills[: args.limit]

    dead, unknown = [], []
    print(f"开始检查 {len(skills)} 条链接（间隔 {args.delay}s，超时 {args.timeout}s）…")
    for i, s in enumerate(skills, 1):
        status, detail = check(s["url"], args.timeout)
        mark = {"ok": "✓", "dead": "✗ 死链", "unknown": "? 无法确认"}[status]
        print(f"[{i}/{len(skills)}] {mark} {s['id']} {s['url']} ({detail})")
        if status == "dead":
            dead.append((s, detail))
        elif status == "unknown":
            unknown.append((s, detail))
        if i < len(skills) and args.delay > 0:
            time.sleep(args.delay)

    print(f"\n结果：正常 {len(skills) - len(dead) - len(unknown)}，"
          f"死链 {len(dead)}，无法确认 {len(unknown)}")
    if dead:
        print("死链清单（请核实后更新 url 或下架条目）：")
        for s, detail in dead:
            print(f"  - {s['id']}（{s['name_zh']}）{s['url']} [{detail}]")
    if unknown:
        print("无法确认（多为限流/网络问题，隔天再查，不要直接下架）：")
        for s, detail in unknown:
            print(f"  - {s['id']} {s['url']} [{detail}]")
    return 1 if (dead and args.strict) else 0


if __name__ == "__main__":
    sys.exit(main())
