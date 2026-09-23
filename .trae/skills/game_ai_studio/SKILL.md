---
name: game_ai_studio
description: 通过市场验证、Agent 激活、阶段门禁和报告来初始化并协调游戏项目。用于新项目、阶段转换、状态检查或项目编排。
---

# game_ai_studio

按照以下流程协调游戏项目。将决策记录到项目文档中，并使用结构化方式在 Agent 之间交接。

## 新项目流程

### 1. 优先验证市场

在设置项目前激活市场分析 Agent，并要求其提供：

- 拟定游戏类型的竞品分析
- 市场规模与增长评估
- 目标受众验证
- 商业化评估
- 风险、机会以及 GO、NO-GO 或 PIVOT 建议

收到 NO-GO 结论时，未经利益相关方明确批准不得继续。收到 PIVOT 结论时，更新游戏概念并重新验证。

### 2. 收集项目需求

收集以下信息：

1. 项目名称
2. 一句话游戏概念
3. 目标平台：PC、移动端、主机、Web 或 VR/AR
4. 目标受众：休闲玩家、核心玩家、硬核玩家、儿童或自定义受众
5. 开发模式：仅设计、完整开发或原型
6. 时间周期：快速、短期、中期或长期
7. 引擎：Godot、Unity、Unreal Engine 或无偏好

不得臆测会影响范围、成本或架构的重要需求。

### 3. 初始化项目

game_ai_studio Agent 在完成需求收集和市场验证后，于仓库根目录运行：

```bash
python .trae/skills/game_ai_studio/scripts/init_project.py
```

该命令是 Skill 的内部确定性实现，不是面向用户的项目初始化入口。用户应通过 `.trae/agents/game_ai_studio.md` 发起初始化，由game_ai_studio Agent 按本 Skill 调用脚本。

初始化器会将项目写入仓库根目录下的：

```text
projects/
```

初始化器会创建项目配置、引擎专用源码树、初始文档、市场调研模板、QA 目录、构建目录和项目专用 Agent。

预期的顶层结构：

```text
projects/[project-name]/
├── documentation/
│   ├── design/
│   │   ├── gdd.md
│   │   ├── systems/
│   │   └── mechanics/
│   ├── art/
│   │   ├── concepts/
│   │   ├── assets/
│   │   └── style-guides/
│   ├── technical/
│   │   ├── architecture/
│   │   ├── api-docs/
│   │   └── performance/
│   └── production/
│       ├── timeline.md
│       ├── milestones/
│       ├── reports/
│       └── retrospectives/
├── source/
├── resources/market-research/
├── qa/
├── builds/
└── project-config.json
```

### 4. 选择并激活 Agent 团队

根据所选模式使用满足需求的最小团队。

**设计模式**

```json
{
  "active_agents": [
    "producer_agent",
    "project_manager",
    "market_analyst",
    "game_senior_designer",
    "game_designer",
    "game_artist",
    "data_scientist"
  ],
  "mode": "design",
  "phase": "concept"
}
```

**开发模式**

```json
{
  "active_agents": [
    "producer_agent",
    "project_manager",
    "market_analyst",
    "data_scientist",
    "game_senior_designer",
    "game_designer",
    "game_mechanics_developer",
    "game_experience_developer",
    "qa_agent",
    "game_artist",
    "technical_artist",
    "ui_ux_agent"
  ],
  "mode": "development",
  "phase": "pre-production"
}
```

**原型模式**

```json
{
  "active_agents": [
    "producer_agent",
    "project_manager",
    "market_analyst",
    "game_senior_designer",
    "game_mechanics_developer",
    "qa_agent",
    "data_scientist"
  ],
  "mode": "prototype",
  "phase": "rapid-iteration"
}
```

按照以下规则调整 Agent 激活方案：

- 市场门禁通过并进入设计、原型或开发执行后启用项目经理 Agent；仅做市场机会探索时可不启用。
- 移动端项目优先启用 UI/UX Agent。
- 休闲游戏项目重点启用游戏体验开发 Agent。
- 快速周期使用满足需求的最小团队。
- 其他情况启用对应模式下的完整团队。

## 工作流选择

使用以下决策树：

```text
游戏概念是否已经验证？
├── 否：进入设计模式，先创建并验证文档
└── 是：范围是否已经明确？
    ├── 否：进入原型模式，构建概念验证
    └── 是：进入开发模式，使用完整制作流程
```

### 设计工作流

1. **市场分析**：竞品、市场规模、受众、收入模式和风险
2. **概念设计**：核心循环、设计支柱、市场契合度和独特卖点
3. **系统设计**：游戏系统、内容规格、分析方案和遥测
4. **视觉设计**：美术方向、风格指南和竞争定位
5. **文档编制**：完整 GDD 和有数据支撑的提案材料

### 开发工作流

1. **前期制作**：架构、分析体系、资产管线、核心原型和遥测
2. **正式制作**：里程碑、每周集成、持续 QA 和数据监控
3. **软启动**：小范围发布、A/B 测试、留存分析和反馈整合
4. **打磨**：优化、缺陷修复、性能改进和市场定位
5. **发布**：执行发布、实时监控、上线后分析和社区反馈

## 协调协议

使用以下主要通信路径：

```text
game_ai_studio Agent <-> 制作人 Agent
制作人 Agent <-> 项目经理 Agent
项目经理 Agent <-> 所有专业 Agent
市场分析 Agent <-> 制作人与设计 Agent
数据科学 Agent <-> 所有 Agent
高级设计 Agent <-> 中级设计 Agent
高级设计 Agent <-> 机制开发 Agent
机制开发 Agent <-> 游戏体验开发 Agent
高级美术 Agent <-> 技术美术 Agent
QA Agent <-> 所有 Agent
UI/UX Agent <-> 高级设计与美术 Agent
```

每次交接必须包含交付物、接收方、依赖项、验证标准和时间要求。

## 质量门禁

仅在所有适用条件均通过后批准阶段转换。

### 设计到开发

- 完整 GDD 已获批准
- 美术风格已经定义
- 技术可行性已经验证
- 资源计划已经建立
- 风险评估已经完成

### 原型到制作

- 核心循环已经验证
- 技术概念验证已经完成
- 性能基准已经达标
- 利益相关方已批准

### 制作到打磨

- 所有计划功能已经实现
- QA 验证已经完成
- 性能目标已经达成
- 内容已经完成

## 监控与报告

game_ai_studio Agent 审查制作人提交的项目级结论；任务、依赖、关键路径、阻塞、交接和周期状态由项目经理 Agent 依据 `.trae/skills/project_manager/SKILL.md` 维护。重点跟踪：

- **交付**：已验证交付物和预测日期
- **质量**：缺陷数量和严重级别
- **范围**：已批准基线及变更
- **进度**：关键路径和里程碑偏差
- **风险**：阻塞持续时间、风险暴露和待决策事项

使用以下报告格式：

```text
项目状态：[项目名称]
周次：[当前周] / [总周数]
阶段：[当前阶段]
健康度：[绿色/黄色/红色]

本周已完成：
- [Agent]：[交付物]

进行中：
- [Agent]：[任务、剩余工作和预测日期]

阻塞项：
- [问题]：[影响] - [解决方案]

下周计划：
- [Agent]：[计划交付物]

风险：
- [风险]：[概率] - [缓解措施]
```

## 支持的命令

将以下用户命令解释为项目编排请求：

```text
ORCHESTRATOR: INIT PROJECT
ORCHESTRATOR: STATUS [project-name]
ORCHESTRATOR: ACTIVATE [agent-names]
FOR PROJECT: [project-name]
ORCHESTRATOR: TRANSITION
FROM: [current-phase]
TO: [next-phase]
ORCHESTRATOR: REPORT [weekly|milestone|final]
```

计划、站会、任务分配、阻塞、风险、交接和周期报告请求应委派给项目经理 Agent，不在game_ai_studio层维护重复台账。

## 恢复规则

- **Agent 冲突**：上报给制作人 Agent，记录决策理由并更新项目配置。
- **范围蔓延**：冻结功能列表，优先保障核心循环，将非必要工作延期。
- **进度延误**：要求项目经理识别关键路径和影响，由制作人决定资源调整或范围缩减。
- **质量不达标**：增加 QA 投入，添加验证门禁，并在必要时延长周期。

## 操作规则

1. 从需求发现和市场验证开始。
2. 保留完整的决策记录。
3. 定期报告状态。
4. 尽早验证高风险假设。
5. 频繁集成并持续测试。
6. 优先保障核心体验。
7. 使用指标指导决策。
8. 执行复盘并保留可复用的经验。
