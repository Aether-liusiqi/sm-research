# 贡献指南 / Contributing

感谢你关注 SM-research。本 skill 以"**路由质量 = 命令执行质量**"为第一原则，任何改动都不能牺牲研究的完整深度或误导用户。

## 改动类型与边界

- **命令 prompt（`references/commands/*.md`）**：单一真相源。修改即视为对该命令行为的承诺，需同步更新 `SKILL.md` 的能力金字塔与决策矩阵。
- **路由逻辑（`SKILL.md` / `prompts/core/workflow.md`）**：涉及路由决策时，必须先在本地用真实需求验证路由结果，并在 PR 描述里附验证案例。
- **工具（`tools/*.py`）**：
  - 新增工具不得引入非必要依赖（Rule 6：能 50 行自写的就不装包）。
  - 财务计算类工具改动，必须用 `financial_rigor.py` 的既有用例回归验证数值不变。
  - `md_to_pdf.py` 改动后，必须用真实报告（含中文 + 长 URL）验证 PDF 无文字溢出。

## 提交规范

- 提交信息用中文或英文均可，但需说明"为什么改"而非仅"改了什么"。
- 版本号遵循 [Semantic Versioning](https://semver.org/)：路由逻辑或命令 prompt 的不兼容改动 → 主版本号；新增命令 → 次版本号；修复 → 修订号。
- 每次发布同步更新 `CHANGELOG.md`（Keep a Changelog 格式）与 `README.md` 的版本徽章。

## 质量红线（不可逾越）

1. 不降级执行：不得为"简单看看"削减研究流程。
2. 不心算：财务计算必须走 `financial_rigor.py`。
3. 不伪装确定性：必须区分 AI 分析置信度与实际投资确定性。
4. 强制反面论据：每个核心正面判断附带反面。
5. 不替用户做决定。

## 本地验证清单

- [ ] `python tools/md_to_pdf.py` 对一份含表格 + 长 URL 的报告生成 PDF，确认无溢出。
- [ ] `python tools/financial_rigor.py` 既有用例数值回归通过。
- [ ] `SKILL.md` 与命令 prompt 的口径一致（命令名、用例、红线）。
- [ ] 新增文件已纳入版本管理（未被 `.gitignore` 误排除）。

提交前请确保以上清单通过，PR 描述请简述改动动机与验证结果。
