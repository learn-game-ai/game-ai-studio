---
alwaysApply: true
---

# 项目结构验证规则

## 适用范围与事实来源

- 仓库工作区结构和 `projects/[project-name]/` 下的游戏项目结构均受本规则约束。
- 创建或修改游戏项目前，必须先读取目标项目的 `project-config.json`，并以其中的引擎和版本为准。
- 目录结构的可执行事实来源是 `.trae/skills/game_ai_studio/scripts/init_project.py`；本规则必须与该脚本保持同步。
- 修改初始化逻辑、目录名称或引擎项目文件时，必须同步更新本规则和相关测试。

## 仓库结构

```text
gamestudio-subagents/
├── .trae/
│   ├── agents/                 # Agent 入口
│   ├── rules/                  # 工作区规则
│   └── skills/                 # Agent Skill 及配套脚本
├── projects/                   # 隔离的游戏项目
├── docs/                       # 使用、开发、验证文档及共享模板
│   └── templates/              # 文档和配置模板
└── README.md                   # 仓库入口文档
```

- 每个游戏项目必须位于独立的 `projects/[project-name]/` 目录，不得跨项目混用配置、Agent、文档、源码、QA 资料或构建产物。

## 游戏项目公共结构

```text
projects/[project-name]/
├── agents/                     # 项目专属 Agent
├── project-config.json         # 项目配置与状态的唯一来源
├── documentation/
│   ├── design/                 # GDD、系统、机制和内容
│   ├── art/                    # 概念、资产和风格指南
│   ├── technical/              # 架构、API 和性能文档
│   └── production/             # 里程碑、复盘和报告
├── resources/
│   └── market-research/        # 市场和竞品研究
├── source/
│   └── project-[project-name]/ # 引擎工程根目录
├── qa/
│   ├── test-plans/
│   ├── bug-reports/
│   ├── playtesting/
│   └── performance-logs/
└── builds/
    ├── alpha/
    ├── beta/
    └── release/
```

### 目录职责

- `agents/` 只保存该项目的定制 Agent。
- `documentation/` 保存设计、技术、美术和制作文档。
- `resources/market-research/` 保存市场验证、竞品和受众资料。
- `source/project-[project-name]/` 保存唯一的引擎工程、源码和游戏资产。
- `qa/` 保存测试计划、检查清单、测试结果、缺陷和性能记录。
- `builds/` 只保存构建或导出产物。
- `project-config.json` 是项目状态、团队、规则、目标和里程碑的配置来源。

## Godot 项目

Godot 项目必须遵循节点、场景组合、信号驱动、资源管理和 GDScript 惯例。

```text
source/project-[project-name]/
├── project.godot
├── scenes/
├── scripts/
├── assets/
│   ├── sprites/
│   ├── models/
│   ├── audio/
│   ├── ui/
│   ├── shaders/
│   └── fonts/
├── autoload/
└── addons/
```

- `project.godot` 必须位于引擎工程根目录并与配置中的 Godot 版本一致。
- 场景放入 `scenes/`，GDScript 放入 `scripts/`，全局单例放入 `autoload/`，插件放入 `addons/`。
- 使用 Godot 内置物理与渲染能力，并为目标平台维护对应导出配置。

## Unity 项目

Unity 项目必须遵循 C# 组件架构、Package Manager、ScriptableObject、UGUI 或 UI Toolkit 及构建流水线惯例。

```text
source/project-[project-name]/
├── Assets/
│   ├── Scripts/
│   ├── Scenes/
│   ├── Prefabs/
│   ├── Materials/
│   ├── Textures/
│   ├── Models/
│   ├── Audio/
│   ├── Animations/
│   ├── Shaders/
│   ├── StreamingAssets/
│   ├── Editor/
│   ├── Resources/
│   └── Plugins/
├── Packages/
│   └── manifest.json
└── ProjectSettings/
    └── ProjectSettings.asset
```

- C# 脚本、场景、预制体和材质必须分别放入对应的 `Assets/` 子目录。
- 包依赖必须通过 `Packages/manifest.json` 管理；项目设置必须保存在 `ProjectSettings/`。
- 优先使用 ScriptableObject 管理数据，并根据项目配置选择 UGUI 或 UI Toolkit。

## Unreal Engine 项目

Unreal Engine 项目必须遵循 Gameplay Framework、Blueprint/C++ 协作、材质、UMG 和平台构建惯例。

```text
source/project-[project-name]/
├── [ProjectName].uproject
├── Content/
│   ├── Blueprints/
│   ├── Maps/
│   ├── Materials/
│   ├── Meshes/
│   ├── Textures/
│   ├── Audio/
│   ├── Animations/
│   ├── UI/
│   ├── Particles/
│   └── Characters/
├── Source/
│   ├── Public/
│   └── Private/
├── Plugins/
└── Config/
```

- `.uproject` 文件必须位于引擎工程根目录，文件名与项目名一致。
- Blueprint、关卡、材质和 UMG 资源必须放入对应的 `Content/` 子目录。
- C++ 公共头文件和私有实现必须分别放入 `Source/Public/` 与 `Source/Private/`。
- Blueprint 用于快速迭代，C++ 用于底层系统或经分析确认的性能关键路径。

## 通用引擎约定

- 仅使用项目配置指定的引擎及版本，不得混用其他引擎的目录、API 或资产格式。
- 创建、移动或重命名文件时，必须保持资源引用及引擎元数据完整。
- 针对平台和引擎能力调整工作流、性能策略与导出设置，不得套用其他引擎的实现方案。
- 引擎名称必须使用初始化器和 `project-config.json` 支持的标准值；发现名称不一致时必须先修复或请求澄清。

## 测试与验证

- 核心机制必须具备与风险相称的单元测试。
- 跨系统行为和关键工作流必须具备集成测试。
- QA 应将适用开发规则转化为测试用例或检查项，并记录违规。
- 每个里程碑必须验证功能、集成、性能、兼容性、用户体验和项目特定成功标准。
- Godot 至少验证 `project.godot` 可加载，且 `scenes/`、`scripts/` 和 `autoload/` 存在。
- Unity 至少验证 `Packages/manifest.json` 与 `ProjectSettings/ProjectSettings.asset` 有效，且 `Assets/Scripts/`、`Assets/Scenes/` 和 `Assets/Prefabs/` 存在。
- Unreal Engine 至少验证 `.uproject` 可加载，且 `Content/Blueprints/`、`Content/Maps/`、`Source/Public/` 和 `Source/Private/` 存在。
- 所有引擎项目都必须验证配置有效、目录符合惯例、资源引用有效且目标平台可构建。
- 修改共享系统、配置模板或初始化逻辑后，必须执行项目工作流和所有受支持引擎的回归检查。
- 测试结果必须报告实际命令、通过项、失败项和未覆盖风险；不得声称未执行的测试已经通过。

## 发布门禁

- 发布前必须满足 `project-config.json` 中的质量门禁和里程碑成功标准。
- 阻断级缺陷、构建失败、性能目标未达成或规则违规未关闭时，不得放行。
- 发布结论必须包含 QA、性能、市场和数据证据，以及已批准的例外清单。
