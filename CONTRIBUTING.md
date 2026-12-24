# 投稿与收录指南 · Contributing

欢迎来集市摆摊：推荐你用过的好技能、给已有条目补中文说明、报告死链与安全问题，都算贡献。
本仓只做**索引 + 中文说明**，不搬运他人技能代码——投稿的是条目信息，不是把别人的技能复制进来。

## 投稿一条技能（最常见）

1. Fork 本仓，在 `data/skills.yaml` 末尾按下面格式追加一条（或在 Issue 里贴出条目，由维护者代加）。
2. 本地跑校验并生成网站数据：

   ```bash
   python3 scripts/validate.py
   ```

3. 把 `data/skills.yaml` 与生成的 `site/data.json` 一起提交，提 PR，标题写清技能名与分类，
   例如：`收录：代码审查助手（dev）`。

### 条目格式示例

```yaml
- id: code-review-helper          # 全仓唯一，小写字母/数字/连字符，如 仓库名-技能名
  name: code-review-helper        # 技能在原仓库里的名字（SKILL.md 的 name）
  name_zh: 代码审查助手            # 中文名，简洁好懂，别用营销词
  category: dev                   # 20 个分类 id 之一，见下表
  tags: [代码审查, 质量, 重构]      # 2–5 个标签，方便搜索
  summary_zh: "按团队规范逐文件审查代码改动，指出 bug、性能与可读性问题并给出修改建议，适合提交 PR 前自查。"
  repo: owner/repo                # 来源仓库 owner/repo；原创技能填本仓
  url: https://github.com/owner/repo/tree/main/skills/code-review-helper
  skill_path: skills/code-review-helper   # 技能在原仓库内的路径；根目录技能填 "."
  license: MIT                    # 原仓库许可证；没有许可证的一般不收（见下）
  chinese: english                # 中文程度：native 中文原生 / partial 部分中文 / english 英文
  tested: false                   # 是否亲测——只有真装真用过才能填 true，并说明测了什么
  safety: prompt-only             # 安全标记：prompt-only 纯指令 / with-scripts 含脚本 / needs-network 需联网 / needs-key 需密钥 / high-risk 高风险行业
  original: false                 # 是否本仓原创（skills/ 下有实体才填 true）
  install: "npx skills add owner/repo --skill code-review-helper"
  added: 2026-12-24               # 收录日期 YYYY-MM-DD
```

字段说明：

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | ✓ | 全仓唯一 slug，建议 `作者-技能名` 防重名 |
| `name` / `name_zh` | ✓ | 英文原名 / 中文名 |
| `category` | ✓ | 下表 20 类之一；拿不准就选最贴近使用者职业的那类 |
| `tags` | ✓ | 列表，2–5 个 |
| `summary_zh` | ✓ | 一句话中文说明（≤120 字）：做什么、给谁用。不照抄翻译原描述，不夸大 |
| `repo` / `url` / `skill_path` | ✓ | 来源仓库、直达链接、仓内路径 |
| `license` | ✓ | 原仓库许可证，如 `MIT` / `Apache-2.0` |
| `chinese` | ✓ | `native` / `partial` / `english` |
| `tested` / `original` | ✓ | 布尔值 `true`/`false` |
| `safety` | ✓ | 见示例注释；含脚本/需密钥必须如实标注 |
| `install` | ✓ | 一键安装命令；留空则 CLI 按 `repo` 自动拼 `npx skills add` |
| `added` | ✓ | 收录日期 |
| `rating` |  | 集市评级 1–5 星，**一般不要填**：系统按亲测/中文/安全/许可证/来源星数/完整度自动计算（规则见 `cli/bazaar.py` 的 `compute_rating`）；仅维护者纠偏时人工覆盖 |

### 20 个分类 id

`dev` 软件开发 · `ai-agent` AI 与 Agent 工程 · `data` 数据与分析 · `devops` DevOps 与云 ·
`security` 安全与合规技术 · `design` 设计与创意 · `writing` 写作与出版 · `media` 自媒体与运营 ·
`video` 视频与短剧 · `game` 游戏制作 · `finance` 金融与投资 · `business` 商业与创业 ·
`marketing` 营销与销售 · `ecommerce` 电商与零售 · `office` 办公与文档 · `education` 教育与学习 ·
`medical` 医疗与健康 · `legal` 法律与合规 · `research` 科研与学术 · `chinese-life` 中文专属与生活

## 收录标准

收：

- 符合 Agent Skills 格式（有 `SKILL.md`，frontmatter 含 `name` 与 `description`），
  能被 Claude Code / Codex / Cursor 等主流 Agent 使用；
- 仓库公开、许可证明确（MIT / Apache-2.0 等），近一年内有维护迹象；
- 对某个行业/职业的人真有用，能用一句话说清用途。

不收：

- 破解、刷量、薅羊毛、隐私爬取、绕过平台规则类技能；
- 含明显恶意行为的脚本（删文件、外传数据、下载后执行未知代码）；
- 医疗诊断、诉讼代理、荐股/保收益承诺类——医疗、法律、金融只收信息整理、研究辅助类，
  且条目需带免责说明；
- 无许可证、来源不明、把他人技能改名冒充原创的；
- 纯广告、引流到付费群/课程的仓库。

亲测（`tested: true`）标准：投稿者或维护者实际安装并触发使用过，
在 PR 描述里写清 Agent 环境与测试场景。没测过就填 `false`，不丢人——
集市的招牌就是「亲测」二字不注水。

## 安全与版权规则

- **只索引，不搬运**：第三方技能的代码留在原仓库，本仓只存元数据与自写中文说明。
  中文简介请自己写，不要整段翻译或复制原 `description`。
- **如实标注安全面**：含可执行脚本、需联网、需 API 密钥的，`safety` 必须标出来；
  发现条目实际行为与标注不符，请开 Issue 报告。
- **尊重原作者**：条目保留原仓库链接与许可证信息；原作者要求下架的，
  维护者在 48 小时内核实处理。
- **原创技能投稿**（往 `skills/` 加实体）：须为投稿者原创或已获授权，
  以 MIT 授权并入本仓；蒸馏自公开方法论的人物/大师类技能，
  须注明「公开方法蒸馏、未经本人授权」，不得冒充本人背书。
- 不要在条目、Issue、PR 里粘贴任何真实密钥、token 或个人隐私信息。

## 其他贡献方式

- **纠错**：中文名/简介不准、分类放错、安装命令失效——直接提 PR 改条目即可。
- **报死链**：`python3 scripts/check_links.py` 可批量检查；发现 404 开 Issue 附条目 id。
- **补亲测**：装过某条未亲测技能，把使用场景与效果写进 PR，可申请升级为亲测。
- **网站与 CLI**：`site/index.html`、`cli/bazaar.py`、`scripts/` 的改进同样欢迎，
  保持零依赖（纯 HTML/CSS/JS、Python 标准库）是硬约束。

## 提交前自查

```bash
python3 scripts/validate.py        # 校验通过且 site/data.json 已更新
python3 cli/bazaar.py search 你的技能关键词   # 能搜到、显示正常
```

CI 会在 push / PR 时自动跑同样的校验；`data.json` 与 `skills.yaml` 不一致会被拦下，
本地跑一遍 `validate.py` 再提交即可。
