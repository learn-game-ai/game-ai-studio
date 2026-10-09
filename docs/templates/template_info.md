# 文档模板说明

本目录保存跨项目复用的文档骨架。模板只定义结构和必填信息，不代表项目已完成对应分析、审批、实现或验证。

项目专属内容应基于模板生成到 `projects/[project-name]/`。具体项目的配置、预算、路径、人员和决策不得写回共享模板。

## 模板清单

| 模板 | 用途 | 建议生成位置 |
| --- | --- | --- |
| [project_config_template.json](project_config_template.json) | 项目配置扩展结构参考 | `project-config.json` |
| [market_analysis_template.md](market_analysis_template.md) | 市场、竞品、受众和 Go/No-Go 分析 | `resources/market-research/` |
| [gdd_template.md](gdd_template.md) | 游戏愿景、核心循环、系统和体验设计 | `documentation/design/` |
| [feature_spec_template.md](feature_spec_template.md) | 单项功能的行为、边界和验收 | `documentation/design/` 或 `documentation/technical/` |
| [engine_setup_template.md](engine_setup_template.md) | 引擎、平台、依赖和技术环境 | `documentation/technical/` |
| [analytics_setup_template.md](analytics_setup_template.md) | 遥测、指标、实验和隐私要求 | `documentation/technical/` |
| [technical_design_template.md](technical_design_template.md) | 复杂系统的架构、数据、接口和质量设计 | `documentation/technical/` |
| [architecture_decision_record_template.md](architecture_decision_record_template.md) | 重大技术决策及其替代方案和后果 | `documentation/technical/architecture/` |
| [handoff_template.md](handoff_template.md) | Agent 或角色之间的交接与验收 | 对应交付物所在目录 |

`project_config_template.json` 只是扩展结构参考。初始化项目和解释实际配置时，
以初始化器行为和目标项目的 `project-config.json` 为准。

## 选择方法

### 项目启动

1. 使用初始化流程创建项目和实际 `project-config.json`。
2. 使用市场分析模板完成市场验证。
3. Go 决策后，根据项目模式创建 GDD、引擎设置和分析方案。

### 需求开发

1. 使用功能规格描述玩家行为、规则、边界和验收。
2. 新增共享或复杂系统，或修改公共接口、协议、存档、渲染管线、并发模型和性能预算时，创建技术设计。
3. 涉及长期影响、明显替代方案或难以逆转的选择时，创建 ADR。
4. 跨角色交付时，使用交接模板记录版本、输入、输出、证据和剩余风险。

### 按项目模式

| 模式 | 最小建议 |
| --- | --- |
| 设计模式 | 项目配置、市场分析、GDD；按需增加分析方案 |
| 原型模式 | 项目配置、市场分析、引擎设置、功能规格；高风险试验增加技术设计或 ADR |
| 开发模式 | 根据实际系统使用全部适用模板，并维护迁移、验收和交接记录 |

模板选择应与项目阶段和风险匹配，不要求为不适用的工作创建空文档。

## 状态与证据

项目文档应区分：

- **草案**：方案尚未批准。
- **评审中**：正在收集跨专业意见。
- **已批准**：方案可以实施，但不代表已经完成。
- **已实现**：正文与当前实现一致。
- **已验证**：当前实现已在声明环境中通过测试或测量。
- **已废弃**：不再适用，并链接替代文档。

历史报告不能作为当前版本的通过证据。所有测试与性能结论应记录实际环境、方法、结果和证据位置。

## 使用要求

- 复制模板后替换所有方括号占位内容。
- 不适用章节保留标题并写明具体理由，避免评审遗漏。
- 使用相对链接关联配置、规格、源码、测试和报告。
- 数字写明单位、环境、来源和通过标准；缺少批准预算时写“待确认”。
- 文档状态必须与实现和验证阶段一致。
- 图中的组件、状态和调用必须映射到实际实现或明确标记的设计目标。
- 公共接口、协议和存档变化必须说明兼容、迁移和回滚。

## 修改模板

1. 确认模板是否被初始化脚本、Agent、测试或其他文档引用。
2. 保留仍在使用的占位符、章节和交接字段。
3. 同步更新所有引用、模板清单和使用说明。
4. 验证 Markdown 相对链接和 Mermaid 语法。
5. 若模板参与自动生成，运行对应项目初始化与回归检查。

当前并非所有模板都由初始化器自动生成。不要仅根据模板存在就声称新项目会自动获得对应文档。

## 相关文档

- [项目文档模板](../项目/项目结构/项目文档模板.md)
- [技术指南](../部门/技术/README.md)
- [项目配置](../项目/项目结构/项目配置.md)
- [项目结构与验证](../../.trae/rules/project/project-structure-and-validation.md)
