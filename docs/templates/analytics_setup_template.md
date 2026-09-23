# 分析设置模板

## 项目分析框架
**项目**：[项目名称]<br>
**引擎**：[Godot/Unity/Unreal Engine]<br>
**平台**：[目标平台]<br>
**设置日期**：[日期]<br>
**数据科学家**：数据科学 Agent

## 核心指标框架

### 玩家参与度指标
| 指标 | 定义 | 目标值 | 采集方式 | 频率 |
|------|------|--------|----------|------|
| 会话时长 | 每次游戏会话的平均时长 | [X 分钟] | [自动/事件] | [实时] |
| 人均会话次数 | 每位活跃玩家的每日会话次数 | [X 次会话] | [自动] | [每日] |
| 留存率（第 1 天） | 1 天后回归的玩家百分比 | [X%] | [队列分析] | [每日] |
| 留存率（第 7 天） | 7 天后回归的玩家百分比 | [X%] | [队列分析] | [每周] |
| 留存率（第 30 天） | 30 天后回归的玩家百分比 | [X%] | [队列分析] | [每月] |
| 功能采用率 | 使用关键功能的玩家百分比 | [X%] | [事件追踪] | [实时] |

### 性能指标
| 指标 | 定义 | 目标值 | 告警阈值 | 监控频率 |
|------|------|--------|----------|----------|
| 帧率 | 游戏过程中的平均 FPS | [60 FPS] | [<45 FPS] | [持续] |
| 加载时间 | 加载游戏或关卡所需的时间 | [<3 秒] | [>5 秒] | [每次会话] |
| 崩溃率 | 以崩溃结束的会话百分比 | [<1%] | [>2%] | [实时] |
| 内存使用量 | 峰值内存消耗 | [<X MB] | [>Y MB] | [持续] |
| 电量消耗 | 电量消耗（移动端） | [<X%/小时] | [>Y%/小时] | [每次会话] |

### 业务指标（如适用）
| 指标 | 定义 | 目标值 | 采集方式 | 频率 |
|------|------|--------|----------|------|
| 转化率 | 完成首次购买的用户百分比 | [X%] | [购买追踪] | [每日] |
| ARPU | 每用户平均收入 | [$X] | [收入分析] | [每月] |
| LTV | 每位用户的生命周期价值 | [$X] | [队列分析] | [每月] |
| CAC | 用户获取成本 | [$X] | [营销归因] | [每次活动] |
| 流失率 | 停止游戏的用户百分比 | [X%] | [留存分析] | [每周] |

## 遥测事件

### 核心游戏事件
```json
{
  "event_category": "gameplay",
  "events": [
    {
      "event_name": "game_start",
      "description": "玩家开始新的游戏会话",
      "parameters": {
        "session_id": "string",
        "player_level": "integer",
        "game_mode": "string",
        "platform": "string"
      },
      "frequency": "once_per_session"
    },
    {
      "event_name": "level_complete",
      "description": "玩家完成关卡或阶段",
      "parameters": {
        "level_id": "string",
        "completion_time": "float",
        "score": "integer",
        "deaths": "integer",
        "difficulty": "string"
      },
      "frequency": "per_level"
    },
    {
      "event_name": "player_death",
      "description": "玩家角色死亡或挑战失败",
      "parameters": {
        "location": "vector3",
        "cause_of_death": "string",
        "time_in_level": "float",
        "player_level": "integer"
      },
      "frequency": "per_death"
    }
  ]
}
```

### 用户体验事件
```json
{
  "event_category": "user_experience",
  "events": [
    {
      "event_name": "feature_usage",
      "description": "玩家使用特定游戏功能",
      "parameters": {
        "feature_name": "string",
        "usage_duration": "float",
        "success": "boolean",
        "context": "string"
      },
      "frequency": "per_usage"
    },
    {
      "event_name": "ui_interaction",
      "description": "玩家与 UI 元素交互",
      "parameters": {
        "ui_element": "string",
        "action_type": "string",
        "screen_name": "string",
        "time_to_interact": "float"
      },
      "frequency": "per_interaction"
    },
    {
      "event_name": "tutorial_step",
      "description": "玩家推进教程流程",
      "parameters": {
        "step_number": "integer",
        "step_name": "string",
        "completion_time": "float",
        "attempts": "integer"
      },
      "frequency": "per_step"
    }
  ]
}
```

### 性能事件
```json
{
  "event_category": "performance",
  "events": [
    {
      "event_name": "performance_sample",
      "description": "定期采集性能指标样本",
      "parameters": {
        "fps": "float",
        "memory_usage": "float",
        "cpu_usage": "float",
        "gpu_usage": "float",
        "temperature": "float"
      },
      "frequency": "every_30_seconds"
    },
    {
      "event_name": "loading_time",
      "description": "加载内容所需的时间",
      "parameters": {
        "content_type": "string",
        "load_duration": "float",
        "content_size": "integer",
        "cache_hit": "boolean"
      },
      "frequency": "per_load"
    }
  ]
}
```

## A/B 测试框架

### 测试类别
1. **核心机制测试**
   - 难度曲线
   - 游戏平衡参数
   - 操作方案
   - 物理设置

2. **用户体验测试**
   - UI 布局和流程
   - 新手引导流程
   - 菜单导航
   - 教程有效性

3. **商业化测试**（如适用）
   - 定价策略
   - 优惠展示方式
   - 购买流程
   - 奖励系统

### 统计框架
**置信水平**：95%<br>
**最小效应量**：[提升 5%]<br>
**最小样本量**：[每个变体 1000 名用户]<br>
**测试持续时间**：[最短 1 周，最长 4 周]<br>
**提前停止规则**：[统计显著性 + 业务显著性]

### 测试实现
```json
{
  "ab_test_structure": {
    "test_id": "string",
    "test_name": "string",
    "hypothesis": "string",
    "variants": [
      {
        "variant_id": "control",
        "description": "当前实现",
        "traffic_percentage": 50
      },
      {
        "variant_id": "treatment",
        "description": "新实现",
        "traffic_percentage": 50
      }
    ],
    "success_metrics": ["primary_metric", "secondary_metric"],
    "guardrail_metrics": ["retention", "crash_rate"],
    "start_date": "YYYY-MM-DD",
    "end_date": "YYYY-MM-DD"
  }
}
```

## 引擎专属实现

### [引擎] 集成
**分析 SDK**：[Unity Analytics/GameAnalytics/自定义]<br>
**事件追踪方式**：[引擎专属方案]<br>
**性能监控**：[引擎性能分析工具]<br>
**数据存储**：[本地/云端方案]

#### 实现示例
```
[用于事件追踪的引擎专属代码示例]
```

### 平台注意事项
**iOS**：[遵守 App Store 指南]<br>
**Android**：[符合 Google Play 要求]<br>
**PC**：[隐私法规 - GDPR/CCPA]<br>
**主机**：[平台专属分析要求]

## 数据隐私与合规

### 数据采集原则
- **最小化采集**：仅采集改进游戏所必需的数据
- **用户同意**：提供清晰的选择加入和选择退出机制
- **数据匿名化**：不采集个人身份信息
- **安全存储**：对数据传输和存储进行加密
- **保留策略**：[X 天/月]的数据保留期限

### 合规要求
- [ ] 遵守 GDPR（欧盟玩家）
- [ ] 遵守 CCPA（加利福尼亚州玩家）
- [ ] 遵守 COPPA（如适用于儿童）
- [ ] 遵守平台隐私政策（iOS/Android/主机）
- [ ] 在游戏内提供透明的隐私政策

## 仪表盘与报告

### 实时仪表盘
**展示的关键指标**：
- 当前活跃玩家数
- 会话时长趋势
- 崩溃率告警
- 性能指标
- 功能使用热力图

### 周报
**利益相关方**：开发团队
**内容**：
- 玩家参与度摘要
- 性能概览
- 功能采用指标
- A/B 测试结果
- 可执行洞察

### 月度业务报告
**利益相关方**：项目领导团队
**内容**：
- 增长指标和趋势
- 收入表现（如适用）
- 市场表现与竞品对比
- 战略建议
- 预测更新

## 数据质量与验证

### 数据验证规则
- [ ] 事件模式验证
- [ ] 数据类型强制校验
- [ ] 数值范围验证
- [ ] 必填字段验证
- [ ] 重复事件检测

### 质量监控
**数据新鲜度**：[可接受的最大延迟]<br>
**完整性**：[最低数据覆盖率]<br>
**准确性**：[依据已知基准进行验证]<br>
**一致性**：[跨平台数据对齐]

## 实施检查清单

### 阶段 1：核心分析（第 1-2 周）
- [ ] 建立基础遥测设施
- [ ] 实现核心参与度指标
- [ ] 集成性能监控
- [ ] 创建实时仪表盘
- [ ] 数据验证与测试

### 阶段 2：高级分析（第 3-4 周）
- [ ] 实现 A/B 测试框架
- [ ] 追踪功能专属事件
- [ ] 建立队列分析
- [ ] 建立自动报告系统
- [ ] 性能优化

### 阶段 3：商业智能（第 5-6 周）
- [ ] 收入追踪（如适用）
- [ ] 建立预测模型
- [ ] 竞品基准分析
- [ ] 高级玩家分群
- [ ] ROI 分析框架

## 成功标准

### 技术成功
- [ ] 所有核心事件均能正确追踪
- [ ] 仪表盘展示实时数据
- [ ] A/B 测试框架可正常运行
- [ ] 数据质量指标达到目标
- [ ] 性能监控已启用

### 业务成功
- [ ] 每周产出可执行洞察
- [ ] 数据驱动决策已有记录
- [ ] 已识别玩家行为模式
- [ ] 已量化游戏改进机会
- [ ] 已证明分析投入的 ROI

---

## 签署与验证

### 技术验证
- [ ] **机制开发 Agent**：玩法事件追踪已批准
- [ ] **技术美术 Agent**：性能监控覆盖全面
- [ ] **QA Agent**：测试与验证框架充分

### 业务验证
- [ ] **市场分析 Agent**：业务指标与市场策略一致
- [ ] **制作人 Agent**：实施时间线和资源已批准
- [ ] **game_ai_studio Agent**：分析框架支持项目目标

**数据科学 Agent 签署**：[日期]<br>
**制作人 Agent 批准**：[日期]<br>
**game_ai_studio Agent 最终批准**：[日期]
