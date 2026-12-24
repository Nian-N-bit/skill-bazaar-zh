#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验 data/skills.yaml 并生成 site/data.json（零依赖，仅标准库）

用法：
    python3 scripts/validate.py            # 校验 + 生成 site/data.json
    python3 scripts/validate.py --no-write # 只校验，不写文件（CI 用）

校验项：字段齐全、id 唯一且为 slug、category 合法、url 格式、
标签/布尔类型、收录日期格式、重复来源等。
有错误时退出码为 1；警告不影响退出码，但请尽量清零。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cli"))

from bazaar import (  # noqa: E402
    SKILL_FIELDS,
    _extract_list,
    load_categories,
    normalize_skill,
    parse_yaml_subset,
)

REQUIRED_NONEMPTY = ["id", "name_zh", "category", "summary_zh"]
BOOL_FIELDS = ["tested", "original"]
CHINESE_OK = {"native", "partial", "english", True, False, "true", "false"}
BOOL_OK = {True, False, "true", "false", "yes", "no", "on", "off", "是", "否"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
REPO_RE = re.compile(r"^[\w.-]+/[\w.-]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def slim(s: dict) -> dict:
    """网站数据瘦身：去掉网站不用的字段与可推导字段（url 由 repo 推导，
    标准 install 由 repo+name 推导，网站端 installCmd 已处理）。"""
    d = {k: v for k, v in s.items()
         if k not in ("skill_path", "chinese_level", "url", "notes_zh")}
    std = f"npx skills add {s['repo']} --skill {s['name']}"
    if d.get("install") == std:
        d.pop("install", None)
    if d.get("name") == d.get("id"):
        d.pop("name", None)
    return d


def main() -> int:
    ap = argparse.ArgumentParser(description="校验 skills.yaml 并生成 site/data.json")
    ap.add_argument("--no-write", action="store_true", help="只校验，不生成 data.json")
    args = ap.parse_args()

    yaml_path = ROOT / "data" / "skills.yaml"
    if not yaml_path.exists():
        yaml_path = ROOT / "data" / "skills.yml"
    if not yaml_path.exists():
        print("✗ 找不到 data/skills.yaml —— 数据文件尚未就绪，无法校验。")
        return 1

    parsed = parse_yaml_subset(yaml_path.read_text(encoding="utf-8"))
    raw_rows = _extract_list(parsed, "skills")
    if not raw_rows:
        print("✗ data/skills.yaml 里没有解析到任何条目，请检查格式"
              "（顶层应为列表，或含 skills: 列表）。")
        return 1

    cats = load_categories(ROOT)
    valid_cats = {c["id"] for c in cats}

    errors, warnings = [], []
    seen_ids, seen_source = {}, {}
    skills = []

    for idx, raw in enumerate(raw_rows, 1):
        where = f"第 {idx} 条"
        if not isinstance(raw, dict):
            errors.append(f"{where}：不是映射（键值对），请检查缩进")
            continue
        sid = str(raw.get("id") or "").strip()
        if sid:
            where = f"条目 {sid}"

        # 字段齐全（url/install/tested/original 可省略：url/install 由 repo+name 推导，布尔默认 false）
        for f in [x for x in SKILL_FIELDS if x not in ("url", "install", "tested", "original", "name")]:
            if f not in raw:
                errors.append(f"{where}：缺少字段 {f}")
        for f in REQUIRED_NONEMPTY:
            if f in raw and not str(raw.get(f) or "").strip():
                errors.append(f"{where}：字段 {f} 不能为空")

        # id 唯一 + slug
        if sid:
            if not ID_RE.match(sid):
                errors.append(f"{where}：id 应为小写字母/数字/连字符/下划线组成的 slug")
            if sid in seen_ids:
                errors.append(f"{where}：id 与第 {seen_ids[sid]} 条重复")
            seen_ids[sid] = idx

        # 分类合法
        cat = str(raw.get("category") or "").strip()
        if cat and cat not in valid_cats:
            errors.append(f"{where}：category「{cat}」不在分类表中"
                          f"（合法值见 data/categories.yaml）")

        # url 格式（本仓原创可为空，推送后补直达链接）
        url = str(raw.get("url") or "").strip()
        if not url and "/" not in str(raw.get("repo") or "") and raw.get("original") not in (True, "true", "yes", "是"):
            errors.append(f"{where}：第三方条目必须填 url 或 owner/repo 格式的 repo")
        if url:
            p = urlparse(url)
            if p.scheme not in ("http", "https") or "." not in p.netloc:
                errors.append(f"{where}：url 格式不对：{url}")

        # 类型
        if "tags" in raw and raw["tags"] is not None and not isinstance(raw["tags"], list):
            errors.append(f"{where}：tags 应为列表，如 tags: [前端, 测试]")
        if isinstance(raw.get("tags"), list) and not raw["tags"]:
            warnings.append(f"{where}：tags 为空，建议至少加 1 个标签方便搜索")
        if "chinese" in raw and raw["chinese"] not in CHINESE_OK:
            errors.append(f"{where}：chinese 应为 native/partial/english，当前为 {raw['chinese']!r}")
        for f in BOOL_FIELDS:
            if f in raw and raw[f] not in BOOL_OK:
                errors.append(f"{where}：{f} 应为 true/false，当前为 {raw[f]!r}")
        # 集市评级：可省略（按规则计算），写了必须是 1-5 整数
        if "rating" in raw and raw["rating"] is not None:
            try:
                rating_ok = 1 <= int(raw["rating"]) <= 5 and \
                    str(raw["rating"]).strip() in ("1", "2", "3", "4", "5")
            except (TypeError, ValueError):
                rating_ok = False
            if not rating_ok:
                errors.append(f"{where}：rating 应为 1-5 整数或省略（自动评级），"
                              f"当前为 {raw['rating']!r}")

        # 日期
        added = str(raw.get("added") or "").strip()
        if added and not DATE_RE.match(added):
            errors.append(f"{where}：added 应为 YYYY-MM-DD，当前为 {added}")

        # 来源仓库
        repo = str(raw.get("repo") or "").strip()
        original = raw.get("original") in (True, "true", "yes", "是")
        if not repo and not original:
            errors.append(f"{where}：第三方条目必须填 repo（owner/repo）")
        elif repo and not original and not REPO_RE.match(repo):
            warnings.append(f"{where}：repo「{repo}」不是 owner/repo 格式，"
                            "CLI 将无法自动拼安装命令")
        source_key = (repo.lower(), str(raw.get("skill_path") or "").strip().lower())
        if repo and source_key in seen_source:
            warnings.append(f"{where}：与 {seen_source[source_key]} 来源仓库+路径相同，"
                            "疑似重复收录")
        seen_source[source_key] = sid or where

        # 许可证 / 安装命令 / 文案长度
        lic = str(raw.get("license") or "").strip()
        if not lic or lic.lower() in ("unknown", "noassertion", "none"):
            warnings.append(f"{where}：license 未明确，收录前请确认原仓库许可证")
        if not original and not str(raw.get("install") or "").strip() and "/" not in repo:
            warnings.append(f"{where}：install 为空且 repo 不可推导安装命令")
        summary = str(raw.get("summary_zh") or "")
        if len(summary) > 120:
            warnings.append(f"{where}：summary_zh 有 {len(summary)} 字，"
                            "建议压到 120 字内（一句话说清做什么、给谁用）")
        if original:
            sp = str(raw.get("skill_path") or "").strip()
            if sp and not (ROOT / sp / "SKILL.md").exists():
                warnings.append(f"{where}：标记为原创，但 {sp}/SKILL.md 不存在，"
                                "CLI 将无法直接复制安装")

        skills.append(normalize_skill(raw))

    # 分类计数（用于网站筛选与 README 核对）
    counts = {c["id"]: 0 for c in cats}
    for s in skills:
        if s["category"] in counts:
            counts[s["category"]] += 1
    empty_cats = [c["name_zh"] for c in cats if counts[c["id"]] == 0]

    print(f"校验 {yaml_path.relative_to(ROOT)}：{len(raw_rows)} 条，"
          f"错误 {len(errors)}，警告 {len(warnings)}")
    for e in errors:
        print(f"  ✗ {e}")
    for w in warnings:
        print(f"  ⚠ {w}")
    if empty_cats:
        print(f"  · 暂无条目的分类（{len(empty_cats)}）：{'、'.join(empty_cats)}")

    if errors:
        print("\n校验未通过，请先修复上面的错误（data.json 未更新）。")
        return 1

    if not args.no_write:
        order = {c["id"]: i for i, c in enumerate(cats)}
        skills_sorted = sorted(
            skills,
            key=lambda s: (order.get(s["category"], 99), -s.get("rating", 0),
                           not s["tested"], not s["original"],
                           s["name_zh"], s["id"]),
        )
        payload = {
            "count": len(skills_sorted),
            "categories": [
                {"id": c["id"], "name_zh": c["name_zh"], "icon": c["icon"],
                 "count": counts[c["id"]]}
                for c in cats
            ],
            "skills": [slim(s) for s in skills_sorted],
        }
        text = json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n"
        for rel in ("site/data.json", "docs/data.json"):  # docs/ 供 GitHub Pages
            out = ROOT / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            # 确定性输出（无时间戳）：数据没变，文件就不变，方便 CI 做 diff 检查
            out.write_text(text, encoding="utf-8")
        from collections import Counter
        dist = Counter(s["rating"] for s in skills_sorted)
        print(f"✓ 已生成 site/data.json 与 docs/data.json（{len(skills_sorted)} 条，"
              f"{len(cats)} 个分类，{len(text.encode('utf-8')) // 1024}KB）")
        print("  集市评级分布：" + " · ".join(
            f"{r}星 {dist.get(r, 0)}" for r in (5, 4, 3, 2, 1)))
    else:
        print("✓ 校验通过（--no-write，未生成 data.json）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
