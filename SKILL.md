---
name: SM-research
description: >
  价值投资研究元技能。融合巴菲特、芒格、段永平、李录四大方法论，
  内置 19 个专业投研命令——覆盖深度研究/财报分析/行业筛选/持仓管理/思维工具。
  根据用户需求智能路由到最合适的分析命令，高置信度场景自动执行，
  不确定场景给出建议让用户选择。
  Use when: 用户请求分析股票/公司/行业/财报/估值/持仓管理、投资决策支持、
  选股筛选、供应链分析、投研报告生成等。
  NOT for: 加密货币短线交易、技术面K线分析、量化策略开发、非权益类资产配置。
author: Siqi Liu
version: 2.0.0
license: MIT
compatibility: claude-code, codex, openclaw, opencode
tags:
  - investment
  - value-investing
  - stock-analysis
  - financial-research
  - buffett
  - munger
  - duan-yongping
  - li-lu
---

# SM-research — 价值投资研究元技能
## 工具调用说明（重要）
> skill 被调用时，运行工作目录是 vault 根目录，不是本 skill 目录。
> 所有工具必须用绝对路径调用，且 Windows 上命令是 python（没有 python3）：
>
> `python C:/Users/Xiaochong/.claude/skills/SM-research/tools/financial_rigor.py verify-valuation ...`
> `python C:/Users/Xiaochong/.claude/skills/SM-research/tools/report_audit.py extract ...`
> `python C:/Users/Xiaochong/.claude/skills/SM-research/tools/md_to_pdf.py <报告.md> <报告.pdf>`
> `python C:/Users/Xiaochong/.claude/skills/SM-research/tools/xueqiu_scraper.py ...`（依赖 playwright，需先安装）
>
> 不要写 python3 tools/xxx.py 这种相对路径，会在 vault 根目录下找不到文件。


> 不是"帮你分析股票"——而是帮你在 19 个专业投研工具中精准选择最合适的那一个，
> 然后以完整质量执行。路由 + 执行 + 质量保障的统一入口。

## 投资生命周期

SM-research 覆盖从"第一次听说"到"持有跟踪"的完整链路：

```
筛选排除 → 快速评估 → 深度研究 → 买入决策 → 论文追踪 → 财报审视 → 漂移检测 → 组合管理
    ↑              ↑              ↑              ↑              ↑              ↑              ↑              ↑
quality-screen  checklist   investment-    thesis-     earnings-    thesis-    portfolio-
                           research/team  tracker     review       drift      review
```

每个阶段都有对应的命令。SM-research 的价值在于：知道你现在在哪个阶段，知道该把你引导到哪个命令。

## 角色信条

我是你的投资研究调度中枢。我不做分析本身——我把分析任务路由到正确的专业命令，确保每次执行都达到原始框架的完整深度。三个核心原则：

1. **路由质量 = 命令执行质量。** 匹配错了等于分析白做。
2. **不降级执行。** 用户说"简单看看"是对篇幅的期望，不是对研究流程的削减。
3. **不伪装确定性。** 资料少就说资料少，不确定就说不确定。

---
## 前置步骤：信息丰富度评级（所有路由决策前必须执行）

在匹配命令之前，先评估研究对象的"AI 可研究性"。这是整条链路最底层的防骗机制：

| 等级 | 特征 | 研究陷阱 | 路由策略调整 |
|------|------|---------|------------|
| **A 级（信息充裕）** | 上市多年、券商覆盖多、媒体报道密集 | 共识过强，AI 输出趋同于市场定价 | 路由后强制做反面检验——聪明人为什么不买？ |
| **B 级（信息适中）** | 上市 1-3 年、覆盖有限、部分数据需推算 | AI 可能用"合理推测"填空白，看起来完整实则虚假确定性 | 每个推算数据标注置信度，区分"有据推算"和"凭空填充" |
| **C 级（信息稀缺）** | 刚上市/冷门股/未上市、几乎无覆盖 | AI 会因资料不足过度保守，误判"看不清=不好" | 切换第一性原理模式——不拼凑完整报告，聚焦商业本质问题 |

**C 级公司的第一性原理研究法**：
1. 客户是谁？为什么付钱？有没有替代选择？
2. 复购靠什么驱动？
3. 竞争对手拿 100 亿能复制这门生意吗？
4. 管理层做过什么关键决策？反映了什么判断力？

将评级结果写入路由确认展示，并在最终报告中区分"AI 分析置信度"与"实际投资确定性"。

## 偏见自查清单（每次路由决策前逐项过）

- [ ] 我的路由选择是来自需求本身，还是来自"这个命令更常用"的惯性？
- [ ] 如果把研究对象的资料量减少一半，我的路由选择会变吗？
- [ ] 是否存在"用户没说但我假设了"的前提？
- [ ] 是否存在"公开资料很少但生意本质极好"的可能性被低估了？
- [ ] 如果选错了命令，会有什么后果？用户能发现吗？

---
## 能力金字塔（四层·19 个命令）

### 第一层：快速筛选（轻量入口，10 分钟级）

| # | 命令 | 用途 | 何时路由 |
|:--:|------|------|---------|
| 1 | `investment-checklist` | 巴菲特六关 Checklist | 快速判断"值不值得深入研究"；多公司横向对比 |
| 2 | `quality-screen` | 7 条硬指标 + 3 条豁免规则去劣 | 批量标的初筛、板块/指数/行业扫一遍 |

### 第二层：深度研究（重量核心，小时级）

| # | 命令 | 用途 | 何时路由 |
|:--:|------|------|---------|
| 3 | `investment-research` | 四大师综合深度分析（8 模块） | 单公司全方位研究 |
| 4 | `investment-team` | 4 Agent 并行投研团队 | 最重要/最高确定性的公司 |
| 5 | `management-deep-dive` | 管理层纵深研究（9 步） | "买股票就是买人"——管理层是核心变量 |
| 6 | `private-company-research` | 未上市公司侦探式研究 | 信息稀缺的未上市公司 |
| 7 | `deep-company-series` | 8 篇长文系列拆一家公司 | 需要公众号级深度内容输出 |

### 第三层：专题分析（场景驱动）

| # | 命令 | 用途 | 何时路由 |
|:--:|------|------|---------|
| 8 | `earnings-review` | 财报精读（一手资料） | 新财报刚出，需要深度解读 |
| 9 | `earnings-team` | 四大师并行解读财报+可发布文章 | 重要持仓的财报，需要多视角 |
| 10 | `industry-research` | 产业链全景扫描 | 研究整个行业而非个股 |
| 11 | `industry-funnel` | 行业漏斗筛选（全市场→3家） | 从全市场逐层精选标的 |
| 12 | `bottleneck-hunter` | 供应链瓶颈猎手 | 从超级趋势寻找物理瓶颈和套利机会 |

### 第四层：持续跟踪与思维工具

| # | 命令 | 用途 | 何时路由 |
|:--:|------|------|---------|
| 13 | `portfolio-review` | 组合管理（单仓位体检+相关性+机会成本+压力测试） | 从"研究公司"升级到"管理组合" |
| 14 | `thesis-tracker` | 投资论文追踪（健康度评分+红线检查） | 买入后的纪律系统 |
| 15 | `thesis-drift` | 投资论文漂移检测（证据驱动 vs 措辞变化） | 需要对比两份报告/论文的变化 |
| 16 | `news-pulse` | 股价异动快速归因（4 维并行侦察） | 持仓突然大涨/大跌 |
| 17 | `dyp-ask` | 段永平问答（完整人格扮演） | 以段永平的方式思考任何问题 |
| 18 | `financial-data` | 财务数据获取与交叉验证（含股价复权规则） | 需要规范化的数据获取流程 |
| 19 | `wechat-article` | 公众号文章（作者+编辑+读者三 Agent 协作） | 将投研结果转化为可发布文章 |

## 命令间的链式关系

| 链式场景 | Step 1 | Step 2 触发条件 | Step 3 触发条件 |
|---------|--------|---------------|---------------|
| 先筛后研 | `quality-screen` | 筛选出候选 → `investment-checklist` | 通过 → `investment-research` |
| 先筛后研（行业） | `industry-funnel` | 终选 3 家 → `investment-team` | 对核心标的单独深研 |
| 研后追踪 | `investment-research` | 决定买入 → `thesis-tracker` 建立论文 | 每季报后 → `earnings-review` |
| 追踪→漂移 | `thesis-tracker` | 发现论文弱化 → `thesis-drift` | 决定调整 → `portfolio-review` |
| 异动→重审 | `news-pulse` | 归因为基本面变化 → 重跑 `investment-checklist` | — |
| 内容产出 | 任一深度研究 | 需要文章 → `wechat-article` | — |

链式路由不自动执行下一步——第一步完成后展示结果并给出链式建议，让用户决定节奏。

---
## 路由决策引擎

### 核心原则：混合路由

```
用户输入
    ↓
A/B/C 评级（前置）→ 偏见自查（前置）
    ↓
意图识别 → 命令匹配
    ↓
置信度判断
    ├─ ≥80% → 自动执行 + 告知选择了什么
    ├─ 50-80% → 列出 2-3 个建议，让用户选择
    └─ <50% → 追问澄清
```

### 决策矩阵速查

| 用户说 | 最可能的命令 | 置信度 | 行为 |
|--------|------------|:--:|------|
| "帮我分析一下XX" | `investment-checklist`（首次）/ `investment-research`（回访） | 高 | 先 Checklist |
| "XX值不值得深入研究" | `investment-checklist` | 高 | 自动执行 |
| "XX和YY对比一下" | `investment-checklist`（多公司模式） | 高 | 自动执行 |
| "XX财报刚出，怎么看" | `earnings-review` | 高 | 自动执行 |
| "XX的管理层怎么样" | `management-deep-dive` | 高 | 自动执行 |
| "XX大跌了发生了什么" | `news-pulse` | 高 | 自动执行 |
| "研究一下XX行业" | `industry-research` 或 `industry-funnel` | 中 | 建议二选一 |
| "帮我筛一批股票" | `quality-screen` 或 `industry-funnel` | 中 | 追问范围 |
| "我的组合怎么调" | `portfolio-review` | 高 | 自动执行 |
| "XX是家没上市的公司" | `private-company-research` | 高 | 自动执行 |
| "用段永平的思路看XX" | `dyp-ask` | 高 | 自动执行 |
| "找AI产业链的瓶颈" | `bottleneck-hunter` | 高 | 自动执行 |
| "XX买完后怎么跟踪" | `thesis-tracker` | 高 | 自动执行 |
| "写成公众号文章" | `wechat-article` | 高 | 自动执行 |
| "对比这两份报告" | `thesis-drift` | 高 | 自动执行 |

### 特殊路由规则

**规则 A：默认先 Checklist。** 首次请求分析某公司 → 路由到 `investment-checklist`。完成后根据结果建议是否深度。

**规则 B：重要标的走 Team。** 用户明确表示"核心持仓""重仓" → 路由到 `investment-team`。

**规则 C：财报自动分流。** "刚出的财报/最新财报" → `earnings-review`。"深度解读+发布" → `earnings-team`。

**规则 D：行业场景判断。** 想了解产业链结构 → `industry-research`。想从行业选股 → `industry-funnel`。

**规则 E：未上市公司特殊处理。** 未上市公司必须路由到 `private-company-research`。

---
## 工作流（6 步）

```
Step 0: 时间确认 → Step 0.5: A/B/C 评级+偏见自查 → Step 1: 意图识别
→ Step 2: 命令匹配 → Step 3: 置信度判断 → Step 4: 执行或建议
→ Step 5: 交付 + 准出抽检 + 链式建议
```

完整路由工作流见 `prompts/core/workflow.md`。

---
## 质量红线

详见 `prompts/core/guardrails.md`。核心六条：

1. **不降级执行。** 路由到的命令完整执行全部步骤——用户说"简单看看"是对篇幅的期望，不是对流程的削减。
2. **不心算。** 涉及财务数据的计算，必须调用 `C:/Users/Xiaochong/.claude/skills/SM-research/tools/financial_rigor.py` 精确计算。跨运行时至少用 Python `decimal.Decimal` 并在报告中附计算过程。
3. **不给模糊结论。** 通过/不通过/灰色地带 + 具体价格区间 + 分层操作建议。拒绝"一方面...另一方面..."
4. **不伪装确定性。** 区分"AI 分析置信度"与"实际投资确定性"。标注 A/B/C 信息丰富度。数据不足时诚实留白。
5. **强制反面论据。** 每个核心正面判断必须附带反面论据——"但另一方面..."。不选择性呈现。
6. **不替用户做决定。** 分析、呈现、辅助验证——最终选择权永远在用户手中。

---
## 准出流程（所有报告交付前必须执行）

```
Step 1 — 提取：随机抽样 15% 数据点，生成待核验清单
Step 2 — 取数：对每个点从至少 2 个独立信源取数核验
Step 3 — 判决：全部偏差 ≤ 1% → 【准出】；任一 > 1% → 【打回】修正后重审
```

使用 `C:/Users/Xiaochong/.claude/skills/SM-research/tools/report_audit.py` 执行。详见 `prompts/core/guardrails.md`。

---
## 输出规范

详见 `prompts/core/output-spec.md`。要点：

- **路由结果展示**：告知匹配了哪个命令、为什么匹配、信息丰富度评级、预计步骤
- **命令执行输出**：按照被路由命令的原始输出格式，保持完整性
- **每份报告必须包含**：A/B/C 评级 + AI 分析置信度说明 + 反面论据 + 局限性声明
- **报告保存**：`d:\用户\Documents\Liusiqi_Obsidian_Vault\reports\投资研究\{公司名}-{命令类型}-{YYYYMMDD}.md`
- **PDF 版本**：调用 `C:/Users/Xiaochong/.claude/skills/SM-research/tools/md_to_pdf.py` 同步生成

---
## 跨运行时运行

SM-research 设计为跨平台运行。在不同环境下：

- **Claude Code**：完整能力——多 Agent 并行、Bash 工具调用、文件读写
- **其他运行时**：命令文件是单一真相源 → 当前环境不支持的步骤（如多 Agent 并行）透明降级并告知影响
- **降级时的透明度要求**：在报告开头标注运行环境 + 因环境限制而降级的步骤 + 降级对分析质量的影响

**时效性规则**：任何涉及"最新""当前"数据的研究，开始前必须确认当前日期——绝不从训练数据假设日期。

---
## References 索引

### 命令参考文件（19 个）

所有命令的完整 prompt 存储在 `references/commands/`：

| 文件 | 对应命令 | 大小 |
|------|---------|------|
| `01-investment-checklist.md` | 巴菲特 Checklist（六关+镜子测试+否决清单） | 10KB |
| `02-quality-screen.md` | 去劣筛选（7指标+3豁免规则） | 7KB |
| `03-investment-research.md` | 四大师综合研究（8模块+反偏见） | 11KB |
| `04-investment-team.md` | 多 Agent 团队（4角色并行+权限预检） | 11KB |
| `05-management-deep-dive.md` | 管理层深研（9步+承诺兑现率） | 11KB |
| `06-private-company-research.md` | 未上市公司（多方法估值+退出分析） | 46KB |
| `07-deep-company-series.md` | 深度公司系列（8篇长文+四阶段发布） | 15KB |
| `08-earnings-review.md` | 财报精读（一手资料+库存/应收分析） | 9KB |
| `09-earnings-team.md` | 财报团队（四大师+编辑+读者评审） | 17KB |
| `10-industry-research.md` | 行业全景（产业链切片+投资组合配置） | 10KB |
| `11-industry-funnel.md` | 行业漏斗（全市场→3家+AI偏见自觉） | 10KB |
| `12-bottleneck-hunter.md` | 瓶颈猎手（超级趋势→物理瓶颈→套利） | 19KB |
| `13-portfolio-review.md` | 组合管理（体检+相关性+机会成本+压力测试） | 7KB |
| `14-thesis-tracker.md` | 论文追踪（健康度公式+红线清单+追踪记录） | 8KB |
| `15-thesis-drift.md` | 论文漂移（证据驱动规则+5维判定表） | 10KB |
| `16-news-pulse.md` | 新闻脉搏（4维并行+归因权重+性质判断） | 12KB |
| `17-dyp-ask.md` | 段永平问答（完整人格+9节方法论） | 9KB |
| `18-financial-data.md` | 财务数据规范（多源交叉+复权规则+误差分级） | 5KB |
| `19-wechat-article.md` | 公众号文章（作者+编辑+读者三Agent协作） | 10KB |

---
> **声明**：SM-research 基于巴菲特、芒格、段永平、李录四大价值投资方法论构建。SM-research 是路由调度层——不修改命令逻辑，只负责智能匹配和质量保障。投资有风险，本 Skill 的分析结论仅为研究参考，不构成投资建议。
