# 引擎专属项目设置模板

## 项目引擎配置
**项目**：[项目名称]<br>
**引擎**：[Godot/Unity/Unreal Engine]<br>
**引擎版本**：[具体版本]<br>
**目标平台**：[平台列表]<br>
**设置日期**：[日期]

---

## Godot 引擎设置
*引擎为 Godot 时使用本节*

### 项目配置
**Godot 版本**：4.4.1（或最新稳定版）<br>
**渲染 API**：Forward+（用于 3D）/ Compatibility（用于 2D 或较旧硬件）<br>
**目标平台**：[所选平台]

#### 项目设置
```gdscript
# project.godot 核心设置
[application]
config/name="[项目名称]"
config/features=PackedStringArray("4.4", "Forward Plus")
config/icon="res://icon.svg"
run/main_scene="res://scenes/Main.tscn"

[rendering]
renderer/rendering_method="forward_plus"
textures/vram_compression/import_etc2_astc=true

[input]
# 为所有平台定义输入映射
# 示例：
move_left={
    "deadzone": 0.5,
    "events": [
        Object(InputEventKey,"resource_local_to_scene":false,"resource_name":"","device":-1,"window_id":0,"alt_pressed":false,"shift_pressed":false,"ctrl_pressed":false,"meta_pressed":false,"pressed":false,"keycode":0,"physical_keycode":65,"key_label":0,"unicode":97,"echo":false,"script":null)
    ]
}
```

#### 目录结构
```
source/
├── scenes/                 # 游戏场景（.tscn）
│   ├── Main.tscn          # 主场景/入口场景
│   ├── Player.tscn        # 玩家角色
│   └── levels/            # 关卡场景
├── scripts/               # GDScript 文件（.gd）
│   ├── Player.gd          # 玩家控制器
│   ├── GameManager.gd     # 全局游戏管理
│   └── autoload/          # 单例脚本
├── assets/
│   ├── sprites/           # 2D 纹理
│   ├── models/            # 3D 模型（.gltf、.fbx）
│   ├── audio/             # 声音（.ogg、.wav）
│   ├── shaders/           # 自定义着色器（.gdshader）
│   └── fonts/             # 字体文件
└── addons/                # Godot 插件
```

#### 最佳实践
- **命名约定**：
  - 场景：PascalCase（PlayerCharacter.tscn）
  - 脚本：snake_case（player_controller.gd）
  - 变量：snake_case（health_points）
  - 常量：UPPER_SNAKE_CASE（MAX_HEALTH）
- **信号**：用于节点之间通信
- **自动加载**：用于全局管理器和单例
- **场景组合**：通过简单场景构建复杂对象
- **资源文件**：使用 `.tres` 保存自定义资源

#### 分析集成
```gdscript
# 分析事件追踪示例
extends Node

signal analytics_event(event_name: String, parameters: Dictionary)

func track_player_action(action: String, location: Vector3):
    var event_data = {
        "action": action,
        "location": location,
        "timestamp": Time.get_unix_time_from_system()
    }
    analytics_event.emit("player_action", event_data)
```

---

## Unity 引擎设置
*引擎为 Unity 时使用本节*

### 项目配置
**Unity 版本**：2023.2 LTS（或最新 LTS 版本）<br>
**渲染管线**：URP（Universal Render Pipeline）<br>
**目标平台**：[所选平台]

#### 项目结构
```
source/
├── Assets/
│   ├── Scripts/           # C# 脚本
│   │   ├── Player/        # 玩家相关脚本
│   │   ├── Managers/      # 游戏管理器
│   │   └── UI/            # UI 脚本
│   ├── Scenes/            # Unity 场景
│   │   ├── MainMenu.unity
│   │   ├── Game.unity
│   │   └── Levels/
│   ├── Prefabs/           # 可复用 GameObject
│   │   ├── Characters/
│   │   ├── Environment/
│   │   └── UI/
│   ├── Materials/         # 材质和着色器
│   ├── Textures/          # 2D 纹理
│   ├── Models/            # 3D 模型
│   ├── Audio/             # 音频文件
│   ├── Animations/        # 动画剪辑
│   └── Resources/         # 运行时可加载资源
├── Packages/              # Package Manager 依赖
└── ProjectSettings/       # Unity 项目设置
```

#### 核心软件包
```json
{
  "dependencies": {
    "com.unity.inputsystem": "1.7.0",
    "com.unity.render-pipelines.universal": "14.0.9",
    "com.unity.textmeshpro": "3.0.6",
    "com.unity.analytics": "4.4.0",
    "com.unity.cinemachine": "2.9.7",
    "com.unity.postprocessing": "3.2.2"
  }
}
```

#### 最佳实践
- **命名约定**：
  - 类：PascalCase（PlayerController）
  - 方法：PascalCase（MovePlayer）
  - 变量：camelCase（currentHealth）
  - 常量：UPPER_CASE（MAX_HEALTH）
- **组件架构**：组合优于继承
- **ScriptableObject**：用于数据资源和配置
- **事件/UnityAction**：用于解耦通信
- **对象池**：用于频繁实例化的对象

#### 分析集成
```csharp
using Unity.Analytics;
using UnityEngine;

public class AnalyticsManager : MonoBehaviour
{
    public static void TrackPlayerAction(string action, Vector3 location)
    {
        var eventData = new Dictionary<string, object>
        {
            {"action", action},
            {"location_x", location.x},
            {"location_y", location.y},
            {"location_z", location.z},
            {"timestamp", System.DateTime.UtcNow.ToString()}
        };
      <br>
        Analytics.CustomEvent("player_action", eventData);
    }
}
```

---

## Unreal Engine 设置
*引擎为 Unreal Engine 时使用本节*

### 项目配置
**Unreal 版本**：5.3（或最新稳定版）<br>
**项目类型**：游戏<br>
**模板**：第三人称/第一人称/空白<br>
**目标平台**：[所选平台]

#### 项目结构
```
source/
├── Content/
│   ├── Blueprints/        # Blueprint 类
│   │   ├── Characters/    # 角色蓝图
│   │   ├── GameMode/      # 游戏模式蓝图
│   │   └── UI/            # 控件蓝图
│   ├── Maps/              # 游戏关卡
│   │   ├── MainMenu.umap
│   │   ├── GameLevel.umap
│   │   └── TestLevel.umap
│   ├── Materials/         # 材质和着色器
│   ├── Meshes/            # 静态网格体和骨骼网格体
│   ├── Textures/          # 纹理资源
│   ├── Audio/             # 音频文件
│   ├── Animations/        # 动画资源
│   ├── Particles/         # Niagara 粒子系统
│   └── UI/                # 控件蓝图
├── Source/                # C++ 源代码（如使用 C++）
│   ├── Public/            # 头文件
│   └── Private/           # 实现文件
├── Config/                # 配置文件
└── Plugins/               # 第三方插件
```

#### 项目设置
```cpp
// .uproject 文件示例
{
    "FileVersion": 3,
    "EngineAssociation": "5.3",
    "Category": "",
    "Description": "",
    "Modules": [
        {
            "Name": "[ProjectName]",
            "Type": "Runtime",
            "LoadingPhase": "Default"
        }
    ],
    "Plugins": [
        {
            "Name": "ModelingToolsEditorMode",
            "Enabled": true
        },
        {
            "Name": "GameplayAbilities",
            "Enabled": true
        }
    ]
}
```

#### 最佳实践
- **命名约定**：
  - Blueprint 类：BP_PlayerCharacter
  - C++ 类：APlayerCharacter（Actor）、UPlayerComponent（Component）
  - 变量：bIsAlive（布尔值）、CurrentHealth（其他类型）
  - 函数：PascalCase（MovePlayer）
- **Blueprint 与 C++**：Blueprint 用于快速迭代，C++ 用于性能关键代码
- **Gameplay Framework**：使用 Pawn、Controller、GameMode、GameState 模式
- **组件架构**：通过组件构建功能
- **数据资源**：用于配置和游戏数据

#### 分析集成
```cpp
// C++ 分析示例
UCLASS()
class GAME_API UAnalyticsManager : public UObject
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintCallable, Category = "Analytics")
    static void TrackPlayerAction(const FString& Action, const FVector& Location);
};

void UAnalyticsManager::TrackPlayerAction(const FString& Action, const FVector& Location)
{
    TMap<FString, FString> EventData;
    EventData.Add(TEXT("action"), Action);
    EventData.Add(TEXT("location"), Location.ToString());
    EventData.Add(TEXT("timestamp"), FDateTime::UtcNow().ToString());
  <br>
    // 发送到分析服务
    // 具体实现取决于所选分析服务提供商
}
```

---

## 跨平台注意事项

### 性能优化
| 平台 | 目标帧率 | 内存限制 | 特殊注意事项 |
|------|----------|----------|----------------|
| PC | 60 FPS | 4-8 GB | 硬件配置多样，支持多种输入方式 |
| 移动端 | 30-60 FPS | 1-4 GB | 续航、触摸输入、性能差异 |
| 主机 | 60 FPS | 固定 RAM | 平台认证、控制器输入 |
| Web | 30-60 FPS | 2-4 GB | WebGL 限制、浏览器兼容性 |

### 输入处理
- **PC**：支持键盘、鼠标和控制器
- **移动端**：触摸手势、陀螺仪、加速度计
- **主机**：平台专属控制器
- **Web**：以键盘和鼠标为主

### 资源优化
```
平台专属设置：
├── 纹理：
│   ├── 移动端：ASTC/PVRTC 压缩，最大 1024x1024
│   ├── PC：BC7/DXT 压缩，最高 4K
│   └── 主机：平台专属格式
├── 音频：
│   ├── 移动端：OGG Vorbis，较低比特率
│   ├── PC：音乐使用未压缩格式/FLAC
│   └── 主机：平台优化格式
└── 模型：
    ├── 移动端：每个角色少于 1 万个三角形
    ├── PC：可变 LOD 系统
    └── 主机：平台优化网格体
```

## 质量保证集成

### 测试框架
```
引擎专属测试：
├── 单元测试：[引擎测试框架]
├── 集成测试：[跨系统验证]
├── 性能测试：[平台专属基准测试]
└── 平台测试：[设备/平台专属验证]
```

### 持续集成
- **版本控制**：Git 和 [引擎] 专属 `.gitignore`
- **构建流水线**：为所有目标平台自动构建
- **测试流水线**：自动执行测试
- **性能监控**：追踪 FPS、内存和加载时间

## 分析与遥测设置

### 引擎专属分析
- **事件追踪**：[引擎专属实现]
- **性能监控**：[引擎性能分析工具集成]
- **崩溃报告**：[平台崩溃报告设置]
- **A/B 测试**：[框架集成方案]

### 数据采集合规
- **隐私设置**：用户同意管理
- **数据最小化**：仅采集必要指标
- **平台合规**：iOS/Android/主机要求
- **GDPR/CCPA**：遵守隐私法规

---

## 实施检查清单

### 阶段 1：基础设置
- [ ] 使用正确设置创建引擎项目
- [ ] 建立目录结构
- [ ] 配置基础输入系统
- [ ] 应用目标平台设置
- [ ] 初始化版本控制

### 阶段 2：框架集成
- [ ] 集成分析 SDK
- [ ] 设置性能监控
- [ ] 实现跨平台输入处理
- [ ] 配置资源管线
- [ ] 建立测试框架

### 阶段 3：平台优化
- [ ] 应用平台专属优化
- [ ] 验证性能目标
- [ ] 满足平台认证要求
- [ ] 验证分析合规性
- [ ] 完成质量保证集成

---

## Agent 验证

### 技术验证
- [ ] **机制开发 Agent**：核心系统架构已批准
- [ ] **技术美术 Agent**：资源管线和性能目标已确认
- [ ] **游戏体验开发 Agent**：输入和反馈系统已验证

### 制作验证
- [ ] **QA Agent**：测试框架全面且可执行
- [ ] **数据科学 Agent**：分析集成完整且合规
- [ ] **制作人 Agent**：设置时间线和里程碑合理

**设置完成日期**：[日期]<br>
**技术负责人 Agent 签署**：[Agent 名称] - [日期]<br>
**制作人 Agent 批准**：[日期]<br>
**game_ai_studio Agent 最终批准**：[日期]
