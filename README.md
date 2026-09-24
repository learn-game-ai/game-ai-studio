# Game AI Studio

Game AI Studio 是一套终端中的 AI 游戏开发团队系统。它通过 1 个game_ai_studio Agent 和 12 个专业 Agent，协作完成市场验证、项目治理、游戏设计、美术、工程、QA 和数据分析，并支持 Godot、Unity 与 Unreal Engine 项目。

完整文档入口见 [`docs/README.md`](docs/README.md)。

## 1. 项目

[项目文档](docs/项目/README.md)说明游戏项目从阶段推进、团队协作、目录配置到单项需求交付的完整工作方式。

### 1.1 项目开发周期

[项目开发周期](docs/项目/项目开发周期.md)按版本成熟度顺序推进：

```text
POC -> MVP -> Pre-Alpha / 垂直切片 -> Alpha -> Beta
    -> Release / Launch -> Live Operations
```

每个阶段都有独立目标、交付物、成功标准和阶段门禁。

### 1.2 项目成员

[项目成员](docs/项目/项目成员/成员职责.md)说明团队层级和 Agent 职责；[成员协作](docs/项目/项目成员/成员协作.md)说明决策边界、任务流转、交接与阶段放行机制。实际启用成员以目标项目的 `project-config.json` 为准。

### 1.3 项目结构

[项目配置](docs/项目/项目结构/项目配置.md)说明标准目录、`project-config.json` 和状态管理；[项目文档模板](docs/项目/项目结构/项目文档模板.md)说明共享模板的用途与约束。

每个游戏项目独立存放在 `projects/[project-name]/` 中，配置、文档、源码、QA 资料和构建产物不得跨项目混用。

### 1.4 项目需求开发

[项目需求开发](docs/项目/项目需求开发/需求开发周期.md)在每个项目阶段内循环执行：

```text
需求提出 -> 需求分析 -> 设计 -> 开发与构建 -> 测试验收
```

## 2. 新手入门

[使用流程](docs/新手入门/使用流程.md)从准备项目资料开始，依次介绍初始化、配置检查、市场验证、制作基线和生命周期推进方式。

快速开始：

```bash
"读取 .trae/agents/game_ai_studio.md，并初始化项目 [name]。"
```

## 附录

[附录](docs/README.md#附录)保留开发规则说明、详细工作流示例、验证资料和路线图。项目执行时，以目标项目的 `project-config.json` 和 `.trae/rules/` 为事实来源。
