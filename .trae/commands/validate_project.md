---
name: validate_project
description: 验证项目初始化结果
type: command
---

# 项目验证：

1. `projects/[name]/project-config.json` 和项目结构符合预期。具体字段和目录见[项目配置](docs/项目/项目结构/项目配置.md)。
2. 项目名称、平台、模式、引擎、阶段和状态正确。
3. `development_rules` 与项目约束一致。
4. `team.active_agents` 符合当前模式和任务。
5. `source/project-[name]/` 符合所选引擎的目录约定。

再报告初始化结果。