# SM-research 📊 — 价值投资研究元技能

> 不是"帮你分析股票"，而是帮你在 19 个专业投研工具中精准选对最合适的那一个，然后以完整质量执行。路由 + 执行 + 质量保障的统一入口。

[![Version](https://img.shields.io/badge/version-2.0.0-blue)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Platforms](https://img.shields.io/badge/platforms-4-orange)]()

> **关键词 / Keywords**: 价值投资 · 股票分析 · 财报 · 估值 · 行业研究 · 巴菲特 · 芒格 · 段永平 · 李录 · 持仓管理 · value-investing · stock-analysis · financial-research · buffett · munger

---

## 这是什么

SM-research 是一个 AI Skill（元技能 / 调度中枢）。它融合**巴菲特、芒格、段永平、李录**四大价值投资方法论，内置 **19 个专业投研命令**，覆盖从"第一次听说一家公司"到"持有后持续跟踪"的完整投资生命周期。

它的核心价值不是"做分析"，而是**路由**：根据需求、信息丰富度（A/B/C 评级）和偏见自查，把你引导到 19 个命令中最合适的那一个，并保障每次执行都达到原始框架的完整深度，不降级、不伪装确定性。

---

## 能力金字塔（四层 · 19 命令）

| 层 | 命令 | 用途 |
|----|------|------|
| 快速筛选 | `investment-checklist` / `quality-screen` | 巴菲特六关 Checklist、去劣批量初筛 |
| 深度研究 | `investment-research` / `investment-team` / `management-deep-dive` / `private-company-research` / `deep-company-series` | 四大师综合研究、多 Agent 团队、管理层纵深、未上市公司侦探式研究、深度长文系列 |
| 专题分析 | `earnings-review` / `earnings-team` / `industry-research` / `industry-funnel` / `bottleneck-hunter` | 财报精读、行业全景、行业漏斗、供应链瓶颈猎手 |
| 跟踪与思维 | `portfolio-review` / `thesis-tracker` / `thesis-drift` / `news-pulse` / `dyp-ask` / `financial-data` / `wechat-article` | 组合管理、投资论文追踪、漂移检测、异动归因、段永平问答、财务数据规范、公众号文章 |

完整命令清单、路由决策矩阵、链式关系见 `SKILL.md`。

---

## 架构

```
SM-research/
├── SKILL.md                       # 核心入口 — 角色 + 路由引擎 + 工作流 + 质量红线
├── prompts/
│   └── core/
│       ├── workflow.md            # 路由工作流（Step 0 → Step 5）
│       ├── guardrails.md          # 质量红线 + 准出流程
│       └── output-spec.md         # 输出规范
├── references/
│   └── commands/                  # 19 个命令的完整 prompt（单一真相源）
│       ├── 01-investment-checklist.md
│       ├── 02-quality-screen.md
│       └── ... (共 19 个)
├── tools/
│   ├── financial_rigor.py         # 财务计算精确引擎（估值/比率，绝不心算）
│   ├── report_audit.py            # 报告准出抽检（抽样取数 + 多源核验）
│   ├── md_to_pdf.py               # 报告 PDF 生成（Markdown → HTML+CSS → Edge 打印）
│   └── xueqiu_scraper.py          # 雪球数据抓取（依赖 playwright）
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
└── .gitignore
```

---

## 四平台安装

### Claude Code

```bash
cp -r SM-research/ ~/.claude/skills/
```

### Codex CLI

```bash
cp -r SM-research/ .agents/skills/
```

### OpenClaw

```bash
cp -r SM-research/ <workspace>/skills/
```

### OpenCode

```bash
cp -r SM-research/ .opencode/skills/
```

安装后无需额外配置，模型会依据 `SKILL.md` 的 `description` 触发词（分析股票/公司/行业/财报/估值/持仓管理 等）自动激活。

---

## 工具

### financial_rigor.py — 财务计算精确引擎

```bash
python tools/financial_rigor.py verify-valuation ...
```

所有涉及财务数据的计算必须走此脚本，杜绝 LLM 心算误差。

### report_audit.py — 报告准出抽检

```bash
python tools/report_audit.py extract ...
```

从报告中随机抽样数据点，从至少 2 个独立信源取数核验，偏差 ≤ 1% 才准出。

### md_to_pdf.py — 报告 PDF 生成

```bash
python tools/md_to_pdf.py <报告.md> <报告.pdf>
```

采用 **Markdown → HTML+CSS → Edge headless 打印** 方案：由浏览器排版引擎原生处理换行、分页与表格，从机制上消除文字溢出页面问题；并内置 `word-break / overflow-wrap` 兜底长 URL 与连续无空格串。依赖 `markdown` 库与系统 Edge/Chrome。

### xueqiu_scraper.py — 雪球数据抓取

```bash
python tools/xueqiu_scraper.py ...
```

依赖 `playwright`，需先 `pip install playwright` 并安装浏览器。

---

## 设计原则

- **路由质量 = 命令执行质量** — 匹配错了等于分析白做。
- **不降级执行** — 用户说"简单看看"是对篇幅的期望，不是对研究流程的削减。
- **不心算** — 财务计算一律走 `financial_rigor.py` 或 Python `decimal.Decimal`。
- **不伪装确定性** — 区分"AI 分析置信度"与"实际投资确定性"，标注 A/B/C 信息丰富度。
- **强制反面论据** — 每个核心正面判断必须附带反面论据，不选择性呈现。
- **不替用户做决定** — 分析、呈现、辅助验证，最终选择权永远在用户手中。

---

## 已知限制

1. **投研结论非投资建议** — 投资有风险，本 Skill 的分析仅供研究参考。
2. **依赖外部数据质量** — 数据准确性取决于信源，已内置多源交叉验证与准出抽检，但无法保证第三方数据本身无误。
3. **非加密货币 / 技术面 / 量化场景** — 不适用于加密货币短线交易、纯技术面 K 线、量化策略开发、非权益类资产配置。
4. **PDF 工具依赖运行环境** — `md_to_pdf.py` 需要 `markdown` 库与系统 Edge/Chrome；`xueqiu_scraper.py` 需要 `playwright`。缺失时对应能力优雅降级并明确告知。

---

## 许可

MIT © 2026 Siqi Liu

---

> *投资是认知的变现。SM-research 帮你把认知对齐到四大师的框架里，但买与不买，永远是你的决定。*
