<div align="center">

# 🏮 技能集市 · skill-bazaar-zh

**中文 AI 技能库 —— 各行各业的 Agent 技能，中文逛明白，一条命令装好。**

*A Chinese bazaar of AI agent skills for every profession: curated, safety-labeled,
with Chinese summaries and one-command install.*

[![GitHub stars](https://img.shields.io/github/stars/Nian-N-bit/skill-bazaar-zh?style=flat-square&color=b23a24)](https://github.com/Nian-N-bit/skill-bazaar-zh/stargazers)
[![Validate](https://img.shields.io/github/actions/workflow/status/Nian-N-bit/skill-bazaar-zh/validate.yml?style=flat-square&label=validate)](https://github.com/Nian-N-bit/skill-bazaar-zh/actions)
[![License: MIT](https://img.shields.io/badge/license-MIT-5c6e3c?style=flat-square)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-147条·20行业-9a6f24?style=flat-square)](#分类导航)


</div>

---

GitHub 上每天都有新的 AI Agent 技能冒出来，但它们散落在英文仓库里：不知道哪个适合自己的行业、
不知道安不安全、装起来还要自己摸索。**技能集市**把这件事做成一个中文集市：

- 🗂️ **各行各业，20 个行业分类**——从软件开发到医疗、法律、电商、教育、游戏制作，
  按职业找技能，不用在英文列表里大海捞针；
- 🇨🇳 **每条都有中文说明**——一句话说清做什么、给谁用，中文原生技能单独标记；
- ✓ **亲测不注水**——标「亲测」的条目是我们真装真用过的；没测过的如实标「未亲测」；
- 🛡️ **安全分级**——纯指令 / 含脚本 / 需联网 / 需密钥，一眼看清再决定装不装；
- ⚡ **一条命令安装**——网站复制即装，或用本仓中文 CLI 搜、看、装；
- ★ **原创招牌**——集市自家出品的投资大师技能包与创作工程技能，MIT 开源，拿走就能用。

> 我们只做索引与中文说明，不搬运他人代码；每条保留原仓库链接与许可证。
> 对外不承诺「全部」——承诺的是**系统化收录、持续扩充、亲测把关**。

## 快速开始

```bash
# 方式一：看中哪条，直接复制网站/条目里的一键安装命令
npx skills add owner/repo --skill 技能名

# 方式二：克隆本仓，用中文 CLI 逛与装（零依赖，Python 3）
git clone https://github.com/Nian-N-bit/skill-bazaar-zh.git
cd skill-bazaar-zh
python3 cli/bazaar.py list --category finance   # 按行业逛
python3 cli/bazaar.py search 小说                # 中文搜索
python3 cli/bazaar.py install 巴菲特             # 原创技能直接复制到 ~/.claude/skills
```

装好后重启你的 Agent（Claude Code / Codex / Cursor 等支持 Agent Skills 的工具）即可触发。

## 分类导航

网站支持按分类筛选与中文搜索；下表链接直达对应摊位（GitHub Pages 部署后生效）。

| 分类 | 适合谁 | 分类 | 适合谁 |
|---|---|---|---|
| [💻 软件开发](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=dev) | 前后端、移动、代码审查、测试 | [💰 金融与投资](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=finance) | 研究、估值、风控、财报 |
| [🤖 AI 与 Agent 工程](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=ai-agent) | MCP、多智能体、提示工程、评测 | [🏢 商业与创业](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=business) | 商业计划、调研、一人公司 |
| [📊 数据与分析](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=data) | SQL、BI、可视化、表格进阶 | [📣 营销与销售](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=marketing) | SEO、广告、增长、CRM |
| [🛠️ DevOps 与云](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=devops) | CI/CD、K8s、监控、SRE | [🛒 电商与零售](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=ecommerce) | 选品、详情页、客服、跨境 |
| [🔐 安全与合规技术](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=security) | 代码审计、防御、隐私、供应链 | [🧰 办公与文档](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=office) | Word、PDF、PPT、会议、邮件 |
| [🎨 设计与创意](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=design) | UI/UX、品牌、插画、动效 | [🎓 教育与学习](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=education) | 备课、出题批改、辅导、语言 |
| [✍️ 写作与出版](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=writing) | 网文、剧本、去 AI 味、翻译 | [🏥 医疗与健康](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=medical) | 文书、文献、健康管理（非诊断） |
| [📱 自媒体与运营](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=media) | 公众号、小红书、B站、抖音 | [⚖️ 法律与合规](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=legal) | 合同审查、法规检索（非法律意见） |
| [🎬 视频与短剧](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=video) | 分镜、提示词、剪辑、配音字幕 | [🔬 科研与学术](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=research) | 文献综述、实验记录、论文 |
| [🎮 游戏制作](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=game) | 玩法、像素美术、引擎、上架 | [🌏 中文专属与生活](https://Nian-N-bit.github.io/skill-bazaar-zh/?cat=chinese-life) | 国内平台、中文排版、生活效率 |

## 精选推荐

<!-- 精选区由维护者挑选 + 脚本校验；全量条目见网站搜索与 data/skills.yaml。
     后续计划：validate.py 扩展生成本节的亲测榜单，避免手工维护过期。 -->

### ★ 原创大师包（本仓 `skills/`，MIT）

把公开的投资方法论蒸馏成可执行的 Agent 技能——不是名人语录集，而是带检查清单、
否决条件与仓位纪律的「员工」。**均为公开方法蒸馏，未经本人授权，不构成投资建议。**

| 岗位 | 技能 | 一句话 |
|---|---|---|
| 股票五大师 | 西蒙斯 · 量化纪律官 `simons_quant` | 信号驱动、机械止盈止损、仓位纪律 |
| | 德鲁肯米勒 · 趋势进攻官 `druckenmiller_trend` | 宏观趋势与板块轮动，逻辑证伪即走 |
| | 巴菲特 · 价值压舱官 `buffett_value` | 优质公司与宽基压舱，现金即弹药，带否决权 |
| | 林奇 · 机会发现官 `lynch_discovery` | 从日常观察挖机会，小仓试错、让赢家跑 |
| | 段永平 · 风控与常识官 `duan_common_sense` | 不懂不投，常识终审，红线全局否决 |
| 基金五将 | 格里芬 · 多策略风控官 `griffin_multistrat` | 多策略分散、回撤限额、砍亏损策略 |
| | 泰珀 · 逆向抄底官 `tepper_contrarian` | 恐慌错杀时分批逆向买入 |
| | 梁文锋 · AI 量化官 `liang_quantai` | 多因子信号与组合优化、波动控制 |
| | 冯柳 · 弱者赔率官 `fengliu_weak` | 承认信息劣势，只在预期极低时出手 |
| | 朱少醒 · 长跑复利官 `zhu_longrun` | 优质核心长期持有、定期定投 |
| 市场分析部 | 马克斯 · 周期与情绪钟摆 `marks_cycle` | 周期定位、第二层次思维 |
| | 德鲁肯米勒 · 宏观版 `druckenmiller_macro` | 流动性、利率与板块轮动报告 |
| | 伯里 · 逆向基本面 `burry_contrarian` | 定价错误、资产负债表与激励分析 |
| | 达摩达兰 · 估值 `damodaran_valuation` | DCF、相对估值与隐含预期 |
| | 墨菲 · 技术分析 `murphy_technical` | 趋势、支撑阻力、动量与跨市场 |

另有创作与工程原创技能：`creative_iteration_diagnosis`（创意稿被否时先定位失败轴再改）、
`document_claim_verification`（对照原文核验文档结论）、`mobile_web_game_landscape`（手机横屏
网页游戏方案）、`platform_game_benchmarking`（做游戏前先对标平台热门作品）。

### ✓ 亲测精选（第三方）

亲测条目持续上架中：在[网站](https://Nian-N-bit.github.io/skill-bazaar-zh/?tested=1)勾选「只看亲测」，
或运行 `python3 cli/bazaar.py list --tested`。用过好技能欢迎按
[投稿指南](CONTRIBUTING.md)推荐，并注明你的亲测场景。

## 网站与 CLI

**网站**（`site/`，纯静态、零依赖，GitHub Pages 直接部署）：
中文搜索、20 分类筛选、亲测/原创/中文原生过滤、卡片一键复制安装命令。
本地预览：

```bash
python3 scripts/validate.py          # 由 data/skills.yaml 生成 site/data.json
python3 -m http.server -d site 8000  # 打开 http://localhost:8000
```

**CLI**（`cli/bazaar.py`，Python 标准库零依赖）：

```bash
python3 cli/bazaar.py list [--category 分类id] [--tested] [--original] [--chinese]
python3 cli/bazaar.py search <关键词...>        # 中文名/简介/标签/来源都能搜
python3 cli/bazaar.py info <id或中文名>          # 详情 + 安全提示
python3 cli/bazaar.py install <id或中文名> [--target claude|agents] [--run] [--force]
```

安装行为刻意保守：**原创技能**从本仓 `skills/` 复制到 `~/.claude/skills`
（或 `--target agents` 的 `~/.agents/skills`）；**第三方技能默认只打印**
`npx skills add …` 命令与安全提示，不自动执行——确认来源可信后手动运行，
或加 `--run` 由 CLI 执行（含 shell 特殊字符的命令拒绝自动执行）。

## 安装方法汇总

1. **一键命令**（推荐）：条目的 `install` 字段或网站卡片上的命令，
   底层是 Vercel 的 `npx skills add owner/repo --skill 名字`，支持 70+ Agent。
2. **本仓 CLI**：见上，适合中文搜索 + 原创技能直装。
3. **手动复制**：把技能文件夹（含 `SKILL.md`）放进 Agent 的技能目录——
   Claude Code 用 `~/.claude/skills/`，Codex / Cursor / Gemini 等共用 `~/.agents/skills/`。

## 数据与管线

单一事实源是 [`data/skills.yaml`](data/skills.yaml)（分类定义在 `data/categories.yaml`），
网站数据、CLI 索引都由它生成，不手改生成物：

```bash
python3 scripts/validate.py       # 校验字段/id/分类/url，生成 site/data.json
python3 scripts/check_links.py    # 可选：HEAD 检查条目链接死链（带超时与限速）
```

push / PR 时 GitHub Actions 自动跑校验，并检查 `site/data.json` 是否与数据同步。

## 投稿入口

- 推荐技能 / 纠错 / 报死链：看 [CONTRIBUTING.md](CONTRIBUTING.md)，里面有条目格式示例、
  收录标准与安全版权规则；也可以直接开 Issue 贴条目。
- 原作者下架请求：开 Issue 说明仓库与条目 id，维护者 48 小时内核实处理。
- 觉得集市有用，点个 ⭐ 就是最大的支持——也欢迎把你的行业摊位补满。

## 免责声明

- 本仓为技能索引与中文说明，第三方技能的版权、许可证与安全性归原作者/原仓库，
  安装前请自行查看其 `SKILL.md`、脚本与许可证；集市的安全标记是辅助判断，不是担保。
- **医疗、法律、金融类技能仅供信息整理、研究与学习，不构成诊断/治疗建议、
  法律意见或投资建议。** 身体不适请就医，重要法律事项请咨询执业律师，
  投资决策请独立判断、自负盈亏。
- 大师方法论类原创技能蒸馏自公开资料，**未经本人授权、非本人背书**，
  不得用于冒充本人或对外营销承诺收益。
- 安装命令会从第三方仓库下载代码到你的机器；含脚本/需密钥的技能请先审后装，
  密钥只放自己的环境变量，不要提交进公开仓库。

## 致谢同类项目

集市站在这些项目肩膀上，特此致谢（排名不分先后）：

- [Agent Skills 开放标准](https://agentskills.io) 与 [anthropics/skills](https://github.com/anthropics/skills)——技能格式的源头；
- Vercel `skills` CLI（`npx skills add`）——跨 Agent 的一键安装器；
- ComposioHQ、VoltAgent 等英文技能合集，以及中文社区的
  `laolaoshiren/claude-code-skills-zh`、`JackyST0/awesome-agent-skills`——
  先行者们证明了中文技能索引的价值；
- 所有被收录技能的原作者——没有你们的开源，就没有这个集市。

## License

[MIT](LICENSE) © 2026 skill-bazaar-zh contributors。
本许可证覆盖本仓原创内容（索引数据、中文说明、网站与 CLI、原创技能）；
被索引的第三方技能遵循其原仓库许可证。
