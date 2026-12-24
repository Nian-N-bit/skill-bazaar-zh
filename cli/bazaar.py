#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""技能集市 skill-bazaar-zh · 命令行工具（零依赖，仅标准库）

用法：
    python3 cli/bazaar.py list [--category dev] [--tested] [--original]
    python3 cli/bazaar.py search <关键词...>
    python3 cli/bazaar.py info <id 或中文名>
    python3 cli/bazaar.py install <id 或中文名> [--target claude|agents] [--run] [--force]

数据来源（按优先级）：
    1. data/skills.yaml   —— 仓库的单一事实源（内置 YAML 子集解析器）
    2. site/data.json     —— scripts/validate.py 生成的网站数据（兜底）
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

# ---------------------------------------------------------------- 分类定义
# 与 data/categories.yaml 保持一致；categories.yaml 存在时以它为准（可改名/加类）。
BUILTIN_CATEGORIES = [
    ("dev", "软件开发", "💻"),
    ("ai-agent", "AI 与 Agent 工程", "🤖"),
    ("data", "数据与分析", "📊"),
    ("devops", "DevOps 与云", "🛠️"),
    ("security", "安全与合规技术", "🔐"),
    ("design", "设计与创意", "🎨"),
    ("writing", "写作与出版", "✍️"),
    ("media", "自媒体与运营", "📱"),
    ("video", "视频与短剧", "🎬"),
    ("game", "游戏制作", "🎮"),
    ("finance", "金融与投资", "💰"),
    ("business", "商业与创业", "🏢"),
    ("marketing", "营销与销售", "📣"),
    ("ecommerce", "电商与零售", "🛒"),
    ("office", "办公与文档", "🧰"),
    ("education", "教育与学习", "🎓"),
    ("medical", "医疗与健康", "🏥"),
    ("legal", "法律与合规", "⚖️"),
    ("research", "科研与学术", "🔬"),
    ("chinese-life", "中文专属与生活", "🌏"),
]

SKILL_FIELDS = [
    "id", "name", "name_zh", "category", "tags", "summary_zh", "repo", "url",
    "skill_path", "license", "chinese", "tested", "safety", "original",
    "install", "added",
]

# 高风险行业：安装/查看时额外提醒
DISCLAIMER_CATEGORIES = {
    "medical": "医疗健康类技能仅供信息整理参考，不构成诊断或治疗建议；身体不适请就医。",
    "legal": "法律类技能仅供信息整理参考，不构成法律意见；重要事项请咨询执业律师。",
    "finance": "金融类技能仅供研究学习，不构成投资建议；大师方法论类技能为公开方法蒸馏，未经本人授权。",
}

# ============================================================ 集市评级（1-5 星）
# 不是用户评分：由公开元数据按固定规则算出，帮用户一眼分清全面/好用程度。
# 依据：亲测 +9、原创 +3、中文原生 +7/部分中文 +4、安全形态（纯指令 +7、
# 需联网 +3、含脚本 +2、需密钥 0、高风险行业 -3 且封顶 4 星）、许可证明确 +5
# （限制性 +1、未明确 -6）、来源仓库 GitHub 星数分档（见下表，2026-12-25 核实，
# 定期更新）、条目完整度（标签/简介覆盖）。总分分档：≥76 五星、≥68 四星、
# ≥56 三星、≥44 二星、其余一星。skills.yaml 可写 rating: 1-5 人工覆盖。
SOURCE_STARS = {  # 来源仓库 GitHub 星数，2026-12-25 经 GitHub API 核实
    "CaseMark/skills": 58, "ComposioHQ/awesome-claude-skills": 82180,
    "JackyST0/awesome-agent-skills": 683,
    "PenglongHuang/chinese-novelist-skill": 6694,
    "VoltAgent/awesome-agent-skills": 38538, "addyosmani/agent-skills": 126596,
    "agentskillexchange/skills": 72, "alirezarezvani/claude-skills": 31609,
    "anbeime/skill": 10734, "aniruddhaadak80/skills": 6,
    "anthropics/skills": 211689, "github/awesome-copilot": 42400,
    "google/skills": 27314, "laolaoshiren/claude-code-skills-zh": 949,
    "lingfengQAQ/webnovel-writer": 8274,
    "masonmosen/muse-video-prompt-skill": 1078, "mattpocock/skills": 356782,
    "obra/superpowers": 343221, "openai/skills": 30761,
    "patch-gg/pixelfx": 13975, "remotion-dev/skills": 10175,
    "stephenturner/skill-deslop": 461, "swaylq/master-skill": 248,
    "vercel-labs/agent-skills": 36322, "wshobson/agents": 44086,
}


def _source_points(repo: str, original: bool) -> int:
    if original:
        return 6  # 本仓原创：无外部星数背书，给中档
    n = SOURCE_STARS.get(repo, 0)
    for floor, pts in ((100000, 24), (30000, 20), (10000, 16), (3000, 12),
                       (1000, 9), (300, 6), (50, 3)):
        if n >= floor:
            return pts
    return 0


def compute_rating(s: dict) -> int:
    """按集市评级规则给归一化后的条目算 1-5 星（见 SOURCE_STARS 上方说明）。"""
    v = 36
    if s.get("tested"):
        v += 9
    if s.get("original"):
        v += 3
    v += {"native": 7, "partial": 4}.get(s.get("chinese_level"), 0)
    v += {"prompt-only": 7, "needs-network": 3, "with-scripts": 2,
          "needs-key": 0, "high-risk": -3}.get(s.get("safety"), 0)
    lic = str(s.get("license") or "")
    v += 5 if lic in ("MIT", "Apache-2.0", "CC0-1.0") else \
        -6 if lic.lower() in ("unknown", "") else 1
    v += _source_points(str(s.get("repo") or ""), bool(s.get("original")))
    n = len(s.get("tags") or [])
    v += 4 if n >= 4 else 2 if n == 3 else -3 if n <= 1 else 0
    length = len(str(s.get("summary_zh") or ""))
    v += 4 if length >= 30 else 2 if length >= 22 else -4 if length < 16 else 0
    if s.get("notes_zh"):
        v += 2
    rating = 5 if v >= 76 else 4 if v >= 68 else 3 if v >= 56 else \
        2 if v >= 44 else 1
    if s.get("safety") == "high-risk":  # 医疗/法律/金融不给满星
        rating = min(rating, 4)
    return rating


def rating_stars(rating) -> str:
    try:
        r = max(1, min(5, int(rating)))
    except (TypeError, ValueError):
        r = 3
    return "★" * r + "☆" * (5 - r)


# ============================================================ YAML 子集解析器
# 支持本仓数据格式：块状映射/列表、行内列表 [a, b]、行内映射 {k: v}、
# 单/双引号字符串、布尔/数字/null、块标量 | 与 >、注释。
# 不支持锚点/别名/多文档——数据文件请勿使用这些特性。

def _strip_comment(s: str) -> str:
    """去掉未加引号的尾随注释（' #' 起始）。"""
    in_s = in_d = False
    for i, ch in enumerate(s):
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s and (i == 0 or s[i - 1] != "\\"):
            in_d = not in_d
        elif ch == "#" and not in_s and not in_d and i > 0 and s[i - 1] in " \t":
            return s[:i].rstrip()
    return s


def _split_top(s: str, sep: str = ",") -> list:
    """按顶层分隔符切分，忽略引号与括号内的分隔符。"""
    parts, buf, depth, in_s, in_d = [], [], 0, False, False
    for i, ch in enumerate(s):
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s and (i == 0 or s[i - 1] != "\\"):
            in_d = not in_d
        elif not in_s and not in_d:
            if ch in "[{":
                depth += 1
            elif ch in "]}":
                depth -= 1
            elif ch == sep and depth == 0:
                parts.append("".join(buf).strip())
                buf = []
                continue
        buf.append(ch)
    tail = "".join(buf).strip()
    if tail or parts:
        parts.append(tail)
    return [p for p in parts if p != ""]


def _parse_scalar(s: str):
    s = s.strip()
    if s == "" or s in ("~", "null", "Null", "NULL"):
        return None
    if len(s) >= 2 and s[0] == '"' and s[-1] == '"':
        try:
            return json.loads(s)
        except Exception:
            return s[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(s) >= 2 and s[0] == "'" and s[-1] == "'":
        return s[1:-1].replace("''", "'")
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        return [_parse_scalar(p) for p in _split_top(inner)] if inner else []
    if s.startswith("{") and s.endswith("}"):
        inner = s[1:-1].strip()
        out = {}
        for part in _split_top(inner) if inner else []:
            k, _, v = part.partition(":")
            out[_parse_scalar(k)] = _parse_scalar(v)
        return out
    low = s.lower()
    if low in ("true", "yes", "on"):
        return True
    if low in ("false", "no", "off"):
        return False
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    if re.fullmatch(r"-?\d+\.\d+", s):
        return float(s)
    return s


def _split_key(content: str):
    """'key: value' -> (key, value)；不是映射行返回 None。"""
    if content.startswith(('"', "'")):
        quote = content[0]
        end = content.find(quote, 1)
        if end > 0 and content[end + 1:end + 2] == ":":
            return content[1:end], content[end + 2:].strip()
        return None
    m = re.match(r"^([^:\s][^:]*?):(?:\s+(.*))?$", content)
    if not m:
        return None
    return m.group(1).strip(), (m.group(2) or "").strip()


def parse_yaml_subset(text: str):
    """解析 YAML 子集，返回 Python 对象（dict / list / 标量 / None）。"""
    lines = []  # [indent, content]
    for raw in text.splitlines():
        if raw.strip() in ("", "---", "...") or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        lines.append([indent, _strip_comment(raw.strip())])
    if not lines:
        return None

    def parse_block(i, indent):
        """从第 i 行起解析一个块，返回 (对象, 下一行下标)。"""
        if i >= len(lines):
            return None, i
        content = lines[i][1]
        if content == "-" or content.startswith("- "):
            return parse_list(i, indent)
        if _split_key(content) is not None:
            return parse_dict(i, indent)
        return _parse_scalar(content), i + 1

    def parse_list(i, indent):
        items = []
        while i < len(lines) and lines[i][0] == indent and (
            lines[i][1] == "-" or lines[i][1].startswith("- ")
        ):
            rest = lines[i][1][1:].strip()
            if rest == "":
                # 嵌套块在更深缩进处
                if i + 1 < len(lines) and lines[i + 1][0] > indent:
                    obj, i = parse_block(i + 1, lines[i + 1][0])
                    items.append(obj)
                else:
                    items.append(None)
                    i += 1
            elif _split_key(rest) is not None:
                # '- key: value'：把该行改写为虚拟缩进 indent+2 的映射首行，
                # 后续同缩进的键自然归入同一条目。
                lines[i] = [indent + 2, rest]
                obj, i = parse_dict(i, indent + 2)
                items.append(obj)
            else:
                items.append(_parse_scalar(rest))
                i += 1
                # 标量后若跟更深缩进的行（罕见），跳过以免死循环
                while i < len(lines) and lines[i][0] > indent:
                    i += 1
        return items, i

    def parse_dict(i, indent):
        out = {}
        while i < len(lines) and lines[i][0] == indent:
            content = lines[i][1]
            if content == "-" or content.startswith("- "):
                break
            kv = _split_key(content)
            if kv is None:
                break
            key, value = kv
            if value in ("|", ">", "|-", ">-", "|+", ">+"):
                # 块标量：收集后续更深缩进的行
                parts, j = [], i + 1
                while j < len(lines) and lines[j][0] > indent:
                    parts.append(lines[j][1])
                    j += 1
                out[key] = ("\n" if value.startswith("|") else " ").join(parts)
                i = j
            elif value == "":
                if i + 1 < len(lines) and lines[i + 1][0] > indent:
                    obj, i = parse_block(i + 1, lines[i + 1][0])
                    out[key] = obj
                elif (
                    i + 1 < len(lines)
                    and lines[i + 1][0] == indent
                    and (lines[i + 1][1] == "-" or lines[i + 1][1].startswith("- "))
                ):
                    # YAML 允许序列与父键同缩进
                    obj, i = parse_list(i + 1, indent)
                    out[key] = obj
                else:
                    out[key] = None
                    i += 1
            else:
                out[key] = _parse_scalar(value)
                i += 1
        return out, i

    obj, _ = parse_block(0, lines[0][0])
    return obj


# ================================================================ 数据加载

def repo_root() -> Path:
    """仓库根目录：优先环境变量，其次脚本所在 cli/ 的上级，再兜底当前目录。"""
    env = os.environ.get("BAZAAR_HOME")
    if env and (Path(env) / "data").is_dir():
        return Path(env)
    here = Path(__file__).resolve().parent.parent
    if (here / "data").is_dir() or (here / "site").is_dir() or (here / "skills").is_dir():
        return here
    cwd = Path.cwd()
    if (cwd / "data" / "skills.yaml").exists():
        return cwd
    return here


def _as_bool(v) -> bool:
    if isinstance(v, bool):
        return v
    if isinstance(v, str):
        return v.strip().lower() in ("true", "yes", "on", "1", "是")
    return bool(v)


def normalize_skill(raw: dict) -> dict:
    s = {f: raw.get(f) for f in SKILL_FIELDS}
    for f in ("id", "name", "name_zh", "category", "summary_zh", "repo",
              "url", "skill_path", "license", "safety", "install", "added"):
        s[f] = "" if s[f] is None else str(s[f]).strip()
    s["summary_zh"] = re.sub(r"\s+", " ", s["summary_zh"])  # 块标量换行压成一行
    if not s["name"]:  # name 可省略，默认等于 id
        s["name"] = s["id"]
    if not s["url"] and "/" in s["repo"]:  # url 可省略，由 repo 推导
        s["url"] = f"https://github.com/{s['repo']}"
    tags = raw.get("tags") or []
    if isinstance(tags, str):
        tags = [t.strip() for t in re.split(r"[,，、]", tags) if t.strip()]
    s["tags"] = [str(t) for t in tags]
    for f in ("tested", "original"):
        s[f] = _as_bool(raw.get(f))
    # chinese 为三档：native 中文原生 / partial 部分中文 / english 英文
    level = str(raw.get("chinese") or "").strip().lower()
    s["chinese_level"] = level if level in ("native", "partial", "english") else ("native" if _as_bool(raw.get("chinese")) else "english")
    s["chinese"] = s["chinese_level"] == "native"
    # 保留未知字段（如 tier / stars），供 info 展示与未来扩展
    for k, v in raw.items():
        if k not in s:
            s[k] = v
    # 集市评级：yaml 写了合法 rating 就用人工值，否则按规则计算
    try:
        explicit = int(raw.get("rating"))
    except (TypeError, ValueError):
        explicit = 0
    s["rating"] = explicit if 1 <= explicit <= 5 else compute_rating(s)
    return s


def _extract_list(parsed, key):
    if isinstance(parsed, list):
        return parsed
    if isinstance(parsed, dict):
        if isinstance(parsed.get(key), list):
            return parsed[key]
        for v in parsed.values():
            if isinstance(v, list):
                return v
    return []


def load_skills(root: Path) -> list:
    yaml_path = root / "data" / "skills.yaml"
    if not yaml_path.exists():
        yaml_path = root / "data" / "skills.yml"
    if yaml_path.exists():
        parsed = parse_yaml_subset(yaml_path.read_text(encoding="utf-8"))
        return [normalize_skill(r) for r in _extract_list(parsed, "skills")
                if isinstance(r, dict)]
    json_path = root / "site" / "data.json"
    if json_path.exists():
        data = json.loads(json_path.read_text(encoding="utf-8"))
        rows = data.get("skills", []) if isinstance(data, dict) else data
        return [normalize_skill(r) for r in rows if isinstance(r, dict)]
    return []


def load_categories(root: Path) -> list:
    """返回 [{'id','name_zh','icon'}...]，以 data/categories.yaml 为准合并内置表。"""
    cats = [{"id": cid, "name_zh": name, "icon": icon}
            for cid, name, icon in BUILTIN_CATEGORIES]
    by_id = {c["id"]: c for c in cats}
    for fname in ("categories.yaml", "categories.yml"):
        p = root / "data" / fname
        if p.exists():
            parsed = parse_yaml_subset(p.read_text(encoding="utf-8"))
            for row in _extract_list(parsed, "categories"):
                if not isinstance(row, dict) or not row.get("id"):
                    continue
                cid = str(row["id"]).strip()
                entry = {
                    "id": cid,
                    "name_zh": str(row.get("name_zh") or row.get("name") or cid),
                    "icon": str(row.get("icon") or row.get("emoji") or ""),
                }
                if cid in by_id:
                    by_id[cid].update({k: v for k, v in entry.items() if v})
                else:
                    cats.append(entry)
                    by_id[cid] = entry
            break
    return cats


def category_name(cats: list, cid: str) -> str:
    for c in cats:
        if c["id"] == cid:
            return f"{c['icon']} {c['name_zh']}".strip()
    return cid or "未分类"


# ================================================================ 展示辅助

def badges(s: dict) -> str:
    marks = []
    if s["original"]:
        marks.append("★原创")
    if s["tested"]:
        marks.append("✓亲测")
    if s["chinese"]:
        marks.append("中文原生")
    return " ".join(marks)


def print_skill_line(s: dict, cats: list) -> None:
    head = f"{s['name_zh'] or s['name'] or s['id']}"
    meta = " · ".join(x for x in [category_name(cats, s["category"]), badges(s)] if x)
    print(f"  {rating_stars(s.get('rating'))} {s.get('rating', '')}星 {head}  [{meta}]")
    if s["summary_zh"]:
        summary = s["summary_zh"]
        print(f"    {summary[:72]}{'…' if len(summary) > 72 else ''}")
    print(f"    id: {s['id']}   来源: {s['repo'] or '本仓原创'}")


def find_skill(skills: list, query: str):
    q = query.strip().lower()
    for s in skills:  # 精确匹配 id / name / 中文名
        if q in (s["id"].lower(), s["name"].lower(), s["name_zh"].lower()):
            return s
    hits = [s for s in skills
            if q in s["id"].lower() or q in s["name"].lower()
            or q in s["name_zh"].lower()]
    return hits[0] if len(hits) == 1 else (hits or None)


def install_command(s: dict) -> str:
    if s["install"]:
        return s["install"]
    if s["repo"] and "/" in s["repo"]:
        cmd = f"npx skills add {s['repo']}"
        if s["name"]:
            cmd += f" --skill {s['name']}"
        return cmd
    return ""


def safety_tips(s: dict) -> list:
    tips = []
    safety = (s["safety"] or "").lower()
    if any(k in safety for k in ("script", "脚本", "exec", "shell")):
        tips.append("该技能包含可执行脚本，安装前请逐个查看 scripts/ 里的内容，确认没有删除文件、外传数据、下载后执行等行为。")
    if any(k in safety for k in ("network", "联网", "api", "key", "密钥", "token")):
        tips.append("该技能需要联网或 API 密钥：只把密钥填进你自己的环境变量/配置文件，不要发给任何人，也不要提交进公开仓库。")
    if any(k in safety for k in ("caution", "high-risk", "高风险", "warning", "危险")):
        tips.append("该条目标记为需谨慎：建议先在隔离环境试用，确认行为符合预期再长期启用。")
    if not s["original"]:
        tips.append("第三方技能：集市只做索引与中文说明，不担保其代码安全。安装前请打开原仓库，扫一眼 SKILL.md 与脚本、许可证和最近更新时间。")
    if s["category"] in DISCLAIMER_CATEGORIES:
        tips.append(DISCLAIMER_CATEGORIES[s["category"]])
    return tips


# ==================================================================== 命令

def cmd_list(args, root, skills, cats) -> int:
    rows = skills
    if args.category:
        valid = {c["id"] for c in cats}
        if args.category not in valid:
            print(f"未知分类「{args.category}」。可用分类：")
            for c in cats:
                print(f"  {c['id']:<14} {c['icon']} {c['name_zh']}")
            return 2
        rows = [s for s in rows if s["category"] == args.category]
    if args.tested:
        rows = [s for s in rows if s["tested"]]
    if args.original:
        rows = [s for s in rows if s["original"]]
    if args.chinese:
        rows = [s for s in rows if s["chinese"]]
    if getattr(args, "min_rating", 0):
        rows = [s for s in rows if s.get("rating", 0) >= args.min_rating]
    if not skills:
        print("集市里还没有条目：data/skills.yaml 不存在或为空，site/data.json 也未生成。")
        print("维护者可先补数据，再运行：python3 scripts/validate.py")
        return 0
    label = category_name(cats, args.category) if args.category else "全部"
    print(f"技能集市 · {label}：共 {len(rows)} 条（全库 {len(skills)} 条）\n")
    order = {c["id"]: i for i, c in enumerate(cats)}
    rows = sorted(rows, key=lambda s: (order.get(s["category"], 99),
                                       -s.get("rating", 0), not s["tested"],
                                       s["name_zh"]))
    shown = rows[: args.limit] if args.limit else rows
    current = None
    for s in shown:
        if not args.category and s["category"] != current:
            current = s["category"]
            n = sum(1 for x in rows if x["category"] == current)
            print(f"【{category_name(cats, current)}】{n} 条")
        print_skill_line(s, cats)
    if len(shown) < len(rows):
        print(f"\n…还有 {len(rows) - len(shown)} 条未显示，用 --limit 0 显示全部，或用 search 缩小范围。")
    return 0


def cmd_search(args, root, skills, cats) -> int:
    keywords = [k.lower() for k in args.keywords]
    scored = []
    for s in skills:
        hay = " ".join([
            s["id"], s["name"], s["name_zh"], s["summary_zh"], s["repo"],
            category_name(cats, s["category"]), " ".join(s["tags"]),
        ]).lower()
        if all(k in hay for k in keywords):
            score = sum(3 for k in keywords if k in s["name_zh"].lower())
            score += sum(2 for k in keywords if k in s["name"].lower())
            score += sum(1 for k in keywords if k in " ".join(s["tags"]).lower())
            scored.append((score, s))
    if not scored:
        print(f"没找到与「{' '.join(args.keywords)}」相关的技能。换个说法试试，或用 list 看全部分类。")
        return 0
    scored.sort(key=lambda x: (-x[0], -x[1].get("rating", 0),
                               not x[1]["tested"], x[1]["name_zh"]))
    print(f"搜索「{' '.join(args.keywords)}」：{len(scored)} 条\n")
    for _, s in scored[: args.limit or len(scored)]:
        print_skill_line(s, cats)
    return 0


def cmd_info(args, root, skills, cats) -> int:
    found = find_skill(skills, args.query)
    if not found:
        print(f"没找到「{args.query}」。用 search 找找看。")
        return 1
    if isinstance(found, list):
        print(f"「{args.query}」匹配到多条，请用 id 精确指定：")
        for s in found:
            print_skill_line(s, cats)
        return 1
    s = found
    print(f"{s['name_zh'] or s['name']}  ({s['name']})")
    print("─" * 48)
    rows = [
        ("id", s["id"]),
        ("分类", f"{category_name(cats, s['category'])}（{s['category']}）"),
        ("集市评级", f"{rating_stars(s.get('rating'))} {s.get('rating', '')} 星"
                     "（按亲测/中文/安全/来源/完整度规则计算，非用户评分）"),
        ("简介", s["summary_zh"]),
        ("标签", "、".join(s["tags"])),
        ("来源仓库", s["repo"] or "本仓原创"),
        ("链接", s["url"]),
        ("技能路径", s["skill_path"]),
        ("许可证", s["license"]),
        ("中文原生", "是" if s["chinese"] else "否"),
        ("亲测", "是 ✓" if s["tested"] else "否（自动收录/未亲测）"),
        ("原创", "是 ★" if s["original"] else "否（第三方）"),
        ("安全标记", s["safety"]),
        ("收录日期", s["added"]),
        ("安装命令", install_command(s) or "（见仓库说明）"),
    ]
    for label, value in rows:
        if value:
            print(f"{label:<6} {value}")
    tips = safety_tips(s)
    if tips:
        print("\n安全提示：")
        for t in tips:
            print(f"  · {t}")
    return 0


def cmd_install(args, root, skills, cats) -> int:
    found = find_skill(skills, args.query)
    if not found:
        print(f"没找到「{args.query}」。用 search 找找看。")
        return 1
    if isinstance(found, list):
        print(f"「{args.query}」匹配到多条，请用 id 精确指定：")
        for s in found:
            print_skill_line(s, cats)
        return 1
    s = found
    print(f"准备安装：{s['name_zh'] or s['name']}（{s['id']}）"
          f"  [{category_name(cats, s['category'])} {badges(s)}]".rstrip())
    for t in safety_tips(s):
        print(f"  ⚠ {t}")

    # 原创技能且本仓 skills/ 下有实体：直接复制到目标 Agent 的技能目录
    if s["original"]:
        candidates = [root / "skills" / s["name"], root / "skills" / s["id"]]
        if s["skill_path"]:
            candidates.append(root / s["skill_path"])
        src = next((p for p in candidates if (p / "SKILL.md").exists()), None)
        if src is not None:
            base = Path.home() / (".claude" if args.target == "claude" else ".agents") / "skills"
            dest = base / src.name
            if dest.exists() and not args.force:
                print(f"\n目标已存在：{dest}\n如需覆盖重装，加 --force。")
                return 1
            base.mkdir(parents=True, exist_ok=True)
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(src, dest)
            print(f"\n✓ 已复制到 {dest}")
            print("重启你的 Agent（或新开会话）后即可触发该技能。")
            return 0
        print("\n（本仓 skills/ 下未找到该原创技能实体，改为给出安装命令。）")

    cmd = install_command(s)
    if not cmd:
        print(f"\n该条目没有现成安装命令，请到原仓库按说明安装：{s['url']}")
        return 1
    print(f"\n安装命令：\n  {cmd}")
    if not args.run:
        print("\n默认只打印、不执行。确认来源可信后，可复制上面的命令手动运行，"
              "或加 --run 由本工具执行。")
        return 0
    if re.search(r"[|;&`$><\n]", cmd):
        print("\n该命令含 shell 特殊字符，出于安全不自动执行，请手动核对后运行。")
        return 1
    print("\n正在执行（--run）…")
    proc = subprocess.run(shlex.split(cmd))
    if proc.returncode == 0:
        print("✓ 安装命令执行完成。重启 Agent 后即可使用。")
    else:
        print(f"✗ 安装命令退出码 {proc.returncode}，请看上方输出排查"
              "（常见原因：未装 Node.js / 网络问题）。")
    return proc.returncode


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="bazaar",
        description="技能集市 skill-bazaar-zh —— 中文 AI 技能库命令行：逛、搜、装。",
    )
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("list", help="列出技能（可按分类/亲测/原创筛选）")
    p.add_argument("--category", "-c", help="分类 id，如 dev / finance / chinese-life")
    p.add_argument("--tested", action="store_true", help="只看亲测条目")
    p.add_argument("--original", action="store_true", help="只看原创条目")
    p.add_argument("--chinese", action="store_true", help="只看中文原生条目")
    p.add_argument("--min-rating", type=int, choices=[1, 2, 3, 4, 5], default=0,
                   help="只看集市评级不低于 N 星的条目")
    p.add_argument("--limit", type=int, default=0, help="最多显示 N 条（0=全部）")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("search", help="按关键词搜索（中文名/简介/标签/来源）")
    p.add_argument("keywords", nargs="+", help="一个或多个关键词，空格分隔为「且」")
    p.add_argument("--limit", type=int, default=0, help="最多显示 N 条（0=全部）")
    p.set_defaults(func=cmd_search)

    p = sub.add_parser("info", help="查看条目详情")
    p.add_argument("query", help="技能 id 或中文名")
    p.set_defaults(func=cmd_info)

    p = sub.add_parser("install", help="安装技能（原创复制到本地；第三方默认只打印命令）")
    p.add_argument("query", help="技能 id 或中文名")
    p.add_argument("--target", choices=["claude", "agents"], default="claude",
                   help="原创技能复制目标：claude=~/.claude/skills（默认），agents=~/.agents/skills")
    p.add_argument("--run", action="store_true",
                   help="第三方技能：直接执行安装命令（默认只打印）")
    p.add_argument("--force", action="store_true", help="目标已存在时覆盖重装")
    p.set_defaults(func=cmd_install)

    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 0
    root = repo_root()
    skills = load_skills(root)
    cats = load_categories(root)
    return args.func(args, root, skills, cats)


if __name__ == "__main__":
    sys.exit(main())
