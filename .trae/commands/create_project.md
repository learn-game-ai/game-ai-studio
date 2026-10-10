---
name: create_project
description: 创建一个新游戏的项目
---

# 创建项目

调用命令，创建一个新项目。
!`python3 scripts/init_project.py`

## 项目结构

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

## 选择并激活 Agent 团队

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