# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-07-21

### Added
- 初始公开发布：价值投资研究元技能（路由调度中枢），融合巴菲特、芒格、段永平、李录四大方法论
- `SKILL.md` 核心入口（角色信条 / A·B·C 信息丰富度评级 / 偏见自查 / 路由决策引擎 / 工作流 / 质量红线 / 准出流程）
- 19 个专业投研命令完整 prompt（`references/commands/`）：覆盖筛选、深度研究、专题分析、持续跟踪与思维工具四层
- `prompts/core/` 工作流、质量红线、输出规范
- `tools/financial_rigor.py` — 财务计算精确引擎（杜绝心算）
- `tools/report_audit.py` — 报告准出抽检（抽样 + 多源核验，偏差 ≤1% 才准出）
- `tools/md_to_pdf.py` — 报告 PDF 生成
- `tools/xueqiu_scraper.py` — 雪球数据抓取（依赖 playwright）
- 四平台兼容：Claude Code / Codex CLI / OpenClaw / OpenCode

### Changed
- `tools/md_to_pdf.py` 由 fpdf 手动布局重写为 **Markdown → HTML+CSS → Edge headless 打印**：由浏览器排版引擎原生处理换行、分页与表格，从机制上消除文字溢出页面问题；内置 `word-break / overflow-wrap` 兜底长 URL 与连续无空格串，并经确定性溢出核验（A4 内容宽度下 `scrollWidth` 不越界，含 300 字符无空格 URL 压力测试通过）
