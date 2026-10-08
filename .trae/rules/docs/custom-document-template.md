---
alwaysApply: true
---

# 自定义文档模板规则

## 模板位置与职责

- 可复用的文档模板统一保存在 `docs/templates/` 中。
- `docs/templates/gdd_template.md` 用于游戏设计文档。
- `docs/templates/feature_spec_template.md` 用于功能规格。
- `docs/templates/technical_design_template.md` 用于复杂系统的技术设计。
- `docs/templates/architecture_decision_record_template.md` 用于重大技术决策记录。
- `docs/templates/handoff_template.md` 用于 Agent 交接。

## 自定义要求

- 需要调整上述文档的默认结构或内容时，应修改对应模板，不得将项目专属内容写入共享模板。
- 项目专属修改应基于模板生成到 `projects/[project-name]/` 的对应文档目录，并遵守项目的 `project-config.json`。
- 修改模板时应保留仍被初始化脚本或 Agent 使用的占位符、章节结构和交接字段。
- 模板名称、路径或必填字段发生变化时，必须同步更新引用该模板的脚本、Agent、测试和文档。
- 提交模板修改前，应验证新项目生成流程及受影响文档的结构和内容。
