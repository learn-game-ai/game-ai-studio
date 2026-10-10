---
name: market_analysic
description: 验证游戏项目的市场可行性
type: command
---

设计或开发前，
- 使用`.trae/agents/market_analyst.md`，
- 调用 `.trae/skills/market_analyst/SKILL.md` 技能，
- 读取 `projects/[name]/project-config.json`，
对游戏项目的市场可行性进行分析。为项目完成市场验证并给出 Go/No-Go 建议。

并要求其提供：
- 拟定游戏类型的竞品分析
- 市场规模与增长评估
- 目标受众验证
- 商业化评估
- 风险、机会以及 GO、NO-GO 或 PIVOT 建议

收到 NO-GO 结论时，未经利益相关方明确批准不得继续。
收到 PIVOT 结论时，更新游戏概念并重新验证。
收到 GO 结论时，才能进入团队配置和后续阶段。