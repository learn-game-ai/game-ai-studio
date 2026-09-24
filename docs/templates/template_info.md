# Game AI Studio 模板
*生产就绪模板 v1.0*

本目录包含 Game AI Studio 系统的核心模板，用于支持市场驱动、数据辅助和引擎优化的游戏开发。

## 📋 可用模板

### 核心项目模板
1. **[project_config_template.json](project_config_template.json)** - 完整的项目配置
   - 市场情报框架
   - 分析设置
   - 引擎专属设置
   - 团队协调结构

2. **[gdd_template.md](gdd_template.md)** - 游戏设计文档
   - 市场分析集成
   - 数据科学框架
   - 引擎专属注意事项
   - Agent 签署机制

### 专项分析模板
3. **[market_analysis_template.md](market_analysis_template.md)** - 市场分析 Agent
   - 竞品分析框架
   - 市场机会评估
   - 通过/不通过决策结构
   - 收入预测

4. **[analytics_setup_template.md](analytics_setup_template.md)** - 数据科学 Agent
   - 遥测事件结构
   - A/B 测试框架
   - 性能监控
   - 隐私合规

### 技术模板
5. **[engine_setup_template.md](engine_setup_template.md)** - 引擎专属设置
   - Godot、Unity、Unreal Engine 配置
   - 跨平台注意事项
   - 性能优化
   - 分析集成

6. **[feature_spec_template.md](feature_spec_template.md)** - 功能规格
   - 市场依据
   - 分析集成
   - 引擎专属实现
   - Agent 审批流程

### 协调模板
7. **[handoff_template.md](handoff_template.md)** - Agent 通信
   - 市场情报验证
   - 技术协调
   - 质量保证
   - 多 Agent 签署

## 🎯 模板类别

### 市场驱动开发
包含市场情报的模板：
- 市场分析模板
- GDD 模板（市场章节）
- 功能规格模板（市场依据）

### 数据辅助决策
包含分析集成的模板：
- 分析设置模板
- 项目配置模板（指标框架）
- 功能规格模板（A/B 测试）

### 引擎优化开发
包含引擎专属指南的模板：
- 引擎设置模板
- GDD 模板（技术章节）
- 功能规格模板（实现章节）

### Agent 协调
用于团队通信的模板：
- 交接模板
- 所有模板（Agent 签署章节）

## 🚀 使用指南

### 启动新项目
1. 使用 **project_config_template.json** 完成初始项目设置
2. 使用 **market_analysis_template.md** 进行市场验证
3. 使用 **analytics_setup_template.md** 建立数据框架
4. 使用 **engine_setup_template.md** 配置技术环境

### 开发期间
1. 使用 **feature_spec_template.md** 定义新功能
2. 使用 **handoff_template.md** 协调 Agent
3. 随设计演进更新 **gdd_template.md**

### Agent 专属用法
- **市场分析 Agent**：market_analysis_template.md
- **数据科学 Agent**：analytics_setup_template.md
- **技术 Agent**：engine_setup_template.md
- **所有 Agent**：handoff_template.md

## 🔧 模板定制

### 项目专属适配
创建项目时会自动定制模板：
- 填充引擎专属章节
- 调整平台要求
- 集成市场背景
- 应用 Agent 团队配置

### 手动定制
可通过以下步骤定制模板：
1. 将模板复制到项目目录
2. 用项目值更新占位符
3. 添加项目专属章节
4. 删除不适用的章节

## 📊 与 Agent 系统集成

### 自动使用模板
Agent 系统会在以下场景自动使用这些模板：
- 创建新项目（project_config_template.json）
- 生成项目文档（gdd_template.md）
- 设置分析（analytics_setup_template.md）
- 配置引擎设置（engine_setup_template.md）

### Agent 协调
模板包含以下签署章节：
- 多 Agent 协作
- 质量验证
- 里程碑跟踪
- 审批流程

## 🎮 引擎专属功能

### Godot 模板
- GDScript 模式和约定
- 基于节点的架构指南
- 信号驱动编程
- 资源管理最佳实践

### Unity 模板
- C# 组件架构
- ScriptableObject 模式
- 事件驱动设计
- Package Manager 集成

### Unreal Engine 模板
- Blueprint 与 C++ 混合方案
- Gameplay Framework 模式
- 基于组件的架构
- 平台专属优化

## 📈 市场情报集成

### 市场分析组成
所有模板均包含市场注意事项：
- 竞争定位
- 玩家需求验证
- 收入模式匹配
- 市场风险评估

### 数据科学集成
模板支持以下分析工作：
- 事件追踪规格
- 性能监控
- A/B 测试框架
- 隐私合规

## ✅ 质量保证

### 模板验证
每个模板均包含：
- 必填字段验证
- Agent 审批检查点
- 质量门禁
- 测试要求

### 生产就绪
模板适用于：
- 专业游戏开发
- 多平台部署
- 市场驱动决策
- 数据辅助优化

## 🔄 版本控制

### 模板版本管理
- 模板随 Agent 系统一同进行版本管理
- 更新时保持向后兼容
- 重大变更会提供迁移指南

### 项目模板快照
- 每个项目记录所使用的模板版本
- 确保整个开发过程的一致性
- 支持模板持续演进

## 📚 其他资源

### 文档
- [Agent 职责](../项目/项目成员/成员职责.md)
- [Agent 协作](../项目/项目成员/成员协作.md)
- [项目配置](../项目/项目结构/项目配置.md)
- [引擎专属结构与验证](../../.trae/rules/project/project-structure-and-validation.md)

### 示例
- 在 `projects/` 目录中查看示例实现
- 查看已完成项目中的模板使用方式
- 查阅 Agent 文档了解模板集成

---

## 🎯 模板选择指南

### 仅设计项目
**必需模板：**
- project_config_template.json
- market_analysis_template.md
- gdd_template.md

**可选模板：**
- analytics_setup_template.md（用于指标规划）

### 原型项目
**必需模板：**
- project_config_template.json
- market_analysis_template.md
- engine_setup_template.md
- feature_spec_template.md

**可选模板：**
- analytics_setup_template.md
- handoff_template.md

### 完整开发项目
**建议使用所有模板：**
- 使用完整模板套件支持全面开发
- 完整的 Agent 协调和验证
- 市场情报和数据科学集成
- 引擎优化和质量保证

---

*模板会自动集成到 Game AI Studio 工作流中，也支持在自定义工作流中手动使用。*
