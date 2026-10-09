# Game AI Studio

Game AI Studio 是一套运行在 Trae 工作区中的 AI 游戏开发团队系统。它以 `game_ai_studio` Agent 为统一入口，通过 12 个专业 Agent 协作完成市场验证、项目治理、游戏设计、美术与 UI、工程实现、质量保证和数据分析。

系统支持 Godot、Unity 和 Unreal Engine，并将每个游戏项目隔离在 `projects/[project-name]/` 中。项目身份、引擎、模式、阶段、团队、规则、里程碑和风险统一记录在项目自己的 `project-config.json` 中。

## 核心能力

- **市场优先**：投入设计或开发前完成竞品、受众、商业化、机会与风险分析，并形成 Go、Pivot 或 No-Go 建议。
- **配置驱动**：根据设计、原型或开发模式激活满足目标所需的 Agent 团队。
- **阶段治理**：使用可衡量的交付物、成功标准和质量门禁控制版本推进。
- **专业协作**：明确制作、项目管理、设计、工程、美术、UI/UX、QA 和数据分析的职责与交接。
- **项目隔离**：不同项目的配置、文档、源码、测试资料、Agent 和构建产物互不混用。
- **多引擎支持**：按目标项目配置生成并约束 Godot、Unity 或 Unreal Engine 工程结构。
- **文档化交付**：提供市场分析、GDD、功能规格、技术设计、ADR、数据方案和 Agent 交接模板。

## 快速开始

### 1. 准备项目信息

开始前准备：

- 项目名称和一句话游戏概念
- 游戏类型、目标平台和目标受众
- 设计、原型或开发模式
- 时间线、引擎及版本
- 1 至 3 个竞品和独特卖点
- 项目专属开发规则

### 2. 调用编排 Agent

在仓库根目录向 Trae 发出：

```text
读取 .trae/agents/game_ai_studio.md，并初始化项目 [name]。
```

`game_ai_studio` Agent 会读取对应 Skill，收集缺失配置，组织市场验证，并在适当阶段调用初始化器创建项目。`.trae/skills/game_ai_studio/scripts/init_project.py` 是 Agent 使用的内部交互式实现，不是推荐的用户入口。

### 3. 检查生成结果

初始化后至少确认：

1. `projects/[name]/project-config.json` 是有效 JSON。
2. 项目名称、平台、模式、引擎、阶段和状态正确。
3. `development_rules` 与项目约束一致。
4. `team.active_agents` 符合当前模式和任务。
5. `source/project-[name]/` 符合所选引擎的目录约定。

### 4. 建立执行基线

市场验证获得 Go 决策后，依次建立制作与项目管理基线：

```text
读取 .trae/agents/producer_agent.md 和 projects/[name]/project-config.json，根据市场结论建立制作基线和质量门禁。

读取 .trae/agents/project_manager.md 和 projects/[name]/project-config.json，建立任务、依赖、风险和状态跟踪。
```

完整步骤见[新手使用流程](docs/新手入门/使用流程.md)。

## 团队

仓库包含 1 个编排 Agent 和 12 个专业 Agent：

| 领域 | Agent | 主要职责 |
| --- | --- | --- |
| 编排 | `game_ai_studio` | 项目发现、初始化、市场门禁、团队配置和阶段转换 |
| 制作 | `producer_agent` | 范围、资源、里程碑、风险接受、质量门禁和发布决策 |
| 管理 | `project_manager` | 任务、依赖、关键路径、阻塞、交接和状态报告 |
| 市场 | `market_analyst` | 竞品、受众、市场机会、商业化和 Go/No-Go 建议 |
| 数据 | `data_scientist` | 遥测、KPI、实验、玩家分群和产品分析 |
| 设计 | `game_senior_designer` | 游戏愿景、设计支柱、核心循环和系统架构 |
| 设计 | `game_designer` | 功能规格、用户故事、内容边界和平衡参数 |
| 工程 | `game_mechanics_developer` | 核心玩法、底层系统、架构、性能和工程测试 |
| 体验 | `game_experience_developer` | 输入响应、动画、音频、粒子、镜头和体验打磨 |
| 美术 | `game_artist` | 视觉方向、风格指南、概念探索和资产标准 |
| 技术美术 | `technical_artist` | 着色器、材质、特效、灯光、后处理和资产优化 |
| UI/UX | `ui_ux_agent` | 用户流程、界面、交互、响应式布局和无障碍 |
| QA | `qa_agent` | 功能、集成、性能、兼容性、体验和发布验证 |

Agent 入口位于 `.trae/agents/`，可复用工作方法位于 `.trae/skills/`。实际启用成员始终以目标项目的 `project-config.json` 为准。

### 开发模式

| 模式 | 目标 | 默认团队范围 |
| --- | --- | --- |
| 设计 | 验证概念并形成市场、玩法、视觉和技术设计 | 编排、制作、项目管理、市场、数据、设计和高级美术 |
| 原型 | 验证核心玩法和高风险技术假设 | 编排、制作、项目管理、市场、数据、高级设计、机制开发和 QA |
| 开发 | 完成工程、美术、数据、QA、发布和运营工作 | 全部 Agent |

模式决定投入深度和团队配置，不替代项目阶段，也不能绕过质量门禁。

## 工作流

### 项目开发周期

项目初始化后先完成市场验证，再按版本成熟度推进：

```mermaid
flowchart LR
    INIT["项目初始化"] --> MARKET["市场验证"]
    MARKET --> DECISION{"Go / Pivot / No-Go"}
    DECISION -->|Go| POC["POC"]
    DECISION -->|Pivot| MARKET
    DECISION -->|No-Go| STOP["停止投入"]
    POC --> MVP["MVP"]
    MVP --> PRE["Pre-Alpha / 垂直切片"]
    PRE --> ALPHA["Alpha"]
    ALPHA --> BETA["Beta"]
    BETA --> RELEASE["Release / Launch"]
    RELEASE --> LIVE["Live Operations"]
```

每次阶段转换都必须使用当前候选构建和最新市场、设计、技术、QA、性能及数据证据。详细目标和门禁见[项目开发周期](docs/项目/项目开发周期/项目开发周期.md)。

### 需求开发周期

每个项目阶段内会包含多项需求和多轮迭代：

```mermaid
flowchart LR
    PROPOSE["需求提出"] --> ANALYZE["需求分析"]
    ANALYZE --> DESIGN["设计"]
    DESIGN --> BUILD["开发与构建"]
    BUILD --> VERIFY["测试验收"]
    VERIFY -->|接受| DONE["纳入候选构建"]
    VERIFY -->|返工| ANALYZE
```

单项需求验收通过不代表项目阶段自动放行。完整流程见[需求开发周期](docs/项目/项目需求开发/需求开发周期.md)。

## 项目结构

```text
projects/[project-name]/
├── agents/                     # 项目专属 Agent
├── project-config.json         # 项目级事实来源
├── documentation/
│   ├── design/                 # GDD、系统、机制和内容
│   ├── art/                    # 概念、资产和风格指南
│   ├── technical/              # 架构、API 和性能文档
│   └── production/             # 里程碑、报告和复盘
├── resources/
│   └── market-research/        # 市场、竞品和受众研究
├── source/
│   └── project-[project-name]/ # 引擎工程、源码和游戏资产
├── qa/                         # 测试计划、缺陷、试玩和性能记录
└── builds/                     # Alpha、Beta 和 Release 构建
```

Godot、Unity 和 Unreal Engine 的工程结构由初始化器按配置生成。具体约束见[项目配置](docs/项目/项目结构/项目配置.md)和[项目结构验证规则](.trae/rules/project/project-structure-and-validation.md)。

## 常用操作

项目状态操作应从仓库根目录通过管理脚本执行：

```bash
# 查看全部项目或指定项目
python .trae/skills/game_ai_studio/scripts/project_manager.py status
python .trae/skills/game_ai_studio/scripts/project_manager.py status [name]

# 恢复、冻结或重置项目
python .trae/skills/game_ai_studio/scripts/project_manager.py resume [name]
python .trae/skills/game_ai_studio/scripts/project_manager.py freeze [name]
python .trae/skills/game_ai_studio/scripts/project_manager.py startover [name]

# 打开交互式项目菜单
python .trae/skills/game_ai_studio/scripts/project_manager.py menu
```

脚本仅使用 Python 标准库。可选环境变量统一放在仓库根目录的 `.env` 或 `.env.local`，但当前脚本尚未读取这些变量；不要假设修改环境变量会改变现有脚本行为。

## 仓库结构

```text
.
├── .trae/
│   ├── agents/                 # Agent 角色、职责和调用入口
│   ├── rules/                  # Agent、配置、文档、项目和工作流规则
│   └── skills/                 # 专业 Skill、参考资料和项目脚本
├── docs/
│   ├── 新手入门/               # 从初始化到生命周期推进
│   ├── 项目/                   # 生命周期、成员、结构和需求开发
│   ├── 部门/                   # 各专业岗位能力模型与技术指南
│   ├── templates/              # 跨项目复用的文档模板
│   ├── engine_configs/         # 三种引擎的通用配置参考
│   └── 附录/                   # 规则、示例和验证资料
├── projects/                   # 相互隔离的游戏项目
└── README.md
```

## 事实来源与执行规则

处理具体项目时按以下优先级读取信息：

1. 目标项目的 `projects/[project-name]/project-config.json`。
2. `.trae/rules/` 中的工作区规则。
3. `.trae/agents/` 与 `.trae/skills/` 中的角色和执行协议。
4. `docs/` 中的通用指南、模板和历史验证资料。

历史报告中的“已通过”不代表当前版本仍然通过。涉及构建、性能、质量或发布结论时，必须重新运行相应检查并记录当前证据。

## 文档导航

| 目标 | 文档 |
| --- | --- |
| 浏览全部文档 | [文档中心](docs/README.md) |
| 第一次使用 | [新手使用流程](docs/新手入门/使用流程.md) |
| 理解完整项目工作方式 | [项目指南](docs/项目/README.md) |
| 查看 Agent 职责与协作 | [成员职责](docs/项目/项目成员/成员职责.md)、[成员协作](docs/项目/项目成员/成员协作.md) |
| 管理项目配置与状态 | [项目配置](docs/项目/项目结构/项目配置.md) |
| 推进单项需求 | [需求开发周期](docs/项目/项目需求开发/需求开发周期.md) |
| 选择交付文档模板 | [模板说明](docs/templates/template_info.md) |
| 查阅专业能力与技术规范 | [部门文档](docs/README.md#3-部门) |
| 查看场景示例 | [工作流示例](docs/附录/工作流示例.md) |
| 验证系统与工作流 | [工作流验证指南](docs/附录/工作流验证.md) |

## License

本项目采用 [MIT License](LICENSE)。
