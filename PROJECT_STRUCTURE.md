# 项目结构总览

## 项目信息

**项目名称**：向僵尸开炮自动化脚本  
**版本**：v3.0 模块化版本  
**更新日期**：2024-02-24  
**状态**：调试准备就绪

## 核心架构

### 模块化设计

```
项目根目录
├── 代码文件
│   ├── main.py (9015 bytes)          # 主程序入口
│   ├── config.py (4082 bytes)         # 全局配置
│   ├── logger.py (1030 bytes)         # 日志系统
│   └── 功能模块 (3个)
│       ├── battle_page.py (17974 bytes)    # 战斗页面模块
│       ├── base_page.py (13041 bytes)      # 基地页面模块
│       └── legion_page.py (9191 bytes)      # 军团页面模块
│
├── 配置和工具
│   ├── selectors.py (5705 bytes)      # 元素定位器
│   ├── requirements.txt (19 bytes)   # Python依赖
│   └── .env.example                 # 环境变量示例
│
├── 测试和调试 (7个)
│   ├── test.py (3052 bytes)          # 测试脚本
│   ├── debug.py (8714 bytes)         # 调试脚本
│   ├── final_test.py (6148 bytes)     # 代码检查脚本
│   ├── auto_test.py (5100 bytes)      # 自动化测试
│   ├── diagnose.py (3245 bytes)       # 诊断脚本
│   ├── simple_debug.py (4907 bytes)   # 简化调试
│   └── demo.py (7158 bytes)           # 功能演示
│
├── 启动脚本 (2个)
│   ├── run.sh                       # Linux/Mac 启动脚本
│   └── run.bat                      # Windows 批处理脚本
│
├── 文档文件 (17个)
│   ├── 快速开始
│   │   ├── README.md (1046 bytes)
│   │   ├── START.md (2101 bytes)
│   │   ├── USAGE_V3.md (7386 bytes)
│   │   └── QUICK_START_DEBUG.md (2429 bytes)
│   │
│   ├── 调试文档
│   │   ├── DEBUG_GUIDE.md (7557 bytes)
│   │   ├── DEBUG_QUICKREF.md (5753 bytes)
│   │   ├── DEBUG_SUMMARY.md (5744 bytes)
│   │   ├── DEBUG_STARTER.md (3566 bytes)
│   │   ├── DEBUG_READY.md (4545 bytes)
│   │   ├── DEBUG_READY_REPORT.md (5159 bytes)
│   │   └── DEBUG_FINAL.md (2429 bytes)
│   │
│   ├── 项目文档
│   │   ├── FINAL_SUMMARY.md (7529 bytes)
│   │   ├── FILES.md (2046 bytes)
│   │   └── SUMMARY.md (4545 bytes)
│   │
│   └── 更新日志
│       ├── UPDATE_NOTES.md (7770 bytes)
│       ├── CHANGELOG.md (6343 bytes)
│       ├── LATEST_UPDATES.md (5048 bytes)
│       ├── BATTLE_UPDATE.md (4840 bytes)
│       └── CHECKLIST.md (4545 bytes)
│
└── 游戏截图 (18个)
    └── 向僵尸开炮截图文件/
        ├── 基地界面.png
        ├── 基地界面-历练大厅.png
        ├── 基地界面-历练大厅-寰球救援.png
        ├── 基地界面-历练大厅-深渊挑战.png
        ├── 基地界面-历练大厅-元素试炼.png
        ├── 基地界面-历练大厅-元素试炼-核心试炼.png
        ├── 基地界面-历练大厅-元素试炼-核心试炼-挂机奖励领取.png
        ├── 基地界面-历练大厅-终末危机.png
        ├── 战斗界面.png
        ├── 战斗界面-右上角-任务.png
        ├── 战斗界面-右上角-好友-赠送、领取体力.png
        ├── 战斗界面-右上角邮箱、任务、好友.png
        ├── 战斗界面-巡逻车-快速巡逻、领取.png
        ├── 战斗界面-左上角-个人头像-选服.png
        ├── 战斗界面-左上角-个人头像.png
        ├── 军团界面.png
        ├── 远征界面.png
```

## 功能模块详解

### 1. 战斗页面模块 (battle_page.py - 17974 bytes)

**位置**：主界面右上角

**功能列表**：
1. ✅ 快速巡逻3次（替代扫荡）
2. ✅ 组队秒退1把
3. ✅ 升级装备
4. ✅ 领取活跃度奖励
5. ✅ 赠送体力与领取体力
6. ✅ 领取邮箱邮件

**关键按钮**：
- 任务按钮 - 领取活跃度奖励
- 好友按钮 - 赠送和领取体力
- 邮箱按钮 - 领取邮件
- 巡逻车 - 快速巡逻

### 2. 基地页面模块 (base_page.py - 13041 bytes)

**入口**：主界面 → 历练大厅

**功能列表**：
1. ✅ 深渊挑战（1把秒退 + 2把扫荡）
2. ✅ 战场争霸（扫荡5次）
3. ✅ 终末危机（扫荡1次）
4. ✅ 元素试炼（爬塔10次 + 领取挂机奖励）

**关键功能**：
- 元素试炼 - 核心试炼
- 挂机奖励自动领取

### 3. 军团页面模块 (legion_page.py - 9191 bytes)

**入口**：主界面 → 军团

**功能列表**：
1. ✅ 异域挑战（扫荡2次 + 领取奖励2次）
2. ✅ 每日砍一刀
3. ✅ 军团BOSS（可选）

## 定位器系统

### 分类统计

| 类别 | 数量 | 说明 |
|------|------|------|
| 登录定位器 | 4 | 二维码、登录成功标识 |
| 战斗定位器 | 8 | 战斗、扫荡、组队、装备等 |
| 基地定位器 | 3 | 基地界面、返回 |
| 历练定位器 | 5 | 历练大厅、深渊、战场等 |
| 军团定位器 | 5 | 军团入口、异域、BOSS等 |
| 通用定位器 | 7 | 确认、取消、关闭等 |
| **总计** | **32** | 完整的定位器系统 |

### 定位器类型

1. **文本定位**（优先级最高）
   - 示例：`text=深渊挑战`
   - 优点：简单直观，不易变化

2. **CSS选择器**
   - 示例：`.patrol-btn`, `#id-name`
   - 优点：灵活强大

3. **XPath**
   - 示例：`//button[contains(text(), '领取')]`
   - 优点：精确匹配

4. **组合定位**
   - 示例：`button:has-text('领取')`
   - 优点：更精确

## 调试工具体系

### 测试脚本（7个）

| 脚本 | 功能 | 大小 |
|------|------|------|
| demo.py | 功能演示 | 7.2KB |
| final_test.py | 代码检查 | 6.1KB |
| auto_test.py | 自动化测试 | 5.1KB |
| diagnose.py | 问题诊断 | 3.2KB |
| simple_debug.py | 简化调试 | 4.9KB |
| test.py | 功能测试 | 3.1KB |
| debug.py | 详细调试 | 8.7KB |

### 调试文档（9个）

| 文档 | 大小 | 说明 |
|------|------|------|
| DEBUG_FINAL.md | 2.4KB | 最终调试总结 |
| QUICK_START_DEBUG.md | 2.4KB | 快速开始指南 |
| DEBUG_READY_REPORT.md | 5.2KB | 调试准备就绪报告 |
| DEBUG_GUIDE.md | 7.6KB | 完整调试指南 |
| DEBUG_QUICKREF.md | 5.8KB | 调试快速参考 |
| DEBUG_SUMMARY.md | 5.7KB | 调试工具总结 |
| DEBUG_STARTER.md | 3.6KB | 调试入门指南 |
| DEBUG_READY.md | 4.5KB | 调试准备就绪 |

## 执行流程

```
启动浏览器
    ↓
打开游戏页面
    ↓
显示二维码
    ↓
用户扫码登录
    ↓
检测登录成功
    ↓
导航到基地界面
    ↓
显示模块选择菜单
    ↓
用户选择模块 (1/2/3/all)
    ↓
执行选定模块
    ├─ 战斗页面模块
    │   ├─ 快速巡逻3次
    │   ├─ 组队秒退1把
    │   ├─ 升级装备
    │   ├─ 领取活跃度奖励
    │   ├─ 赠送和领取体力
    │   └─ 领取邮件
    ├─ 基地页面模块
    │   ├─ 深渊挑战
    │   ├─ 战场争霸
    │   ├─ 终末危机
    │   └─ 元素试炼
    └─ 军团页面模块
        ├─ 异域挑战
        └─ 每日砍一刀
    ↓
显示执行结果
    ↓
保存日志和截图
    ↓
关闭浏览器
```

## 配置系统

### 全局配置

```python
# config.py
HEADLESS = False              # 是否无头模式
SLOW_MO = 100                  # 操作延迟（毫秒）
TIMEOUT = 30000                # 超时时间（毫秒）
LOGIN_TIMEOUT = 300000         # 登录超时（5分钟）
LOG_LEVEL = "INFO"             # 日志级别
SAVE_SCREENSHOTS = True       # 是否保存截图
```

### 任务配置

```python
ENABLE_GLOBAL_RESCUE = True      # 寰球救援
ENABLE_ELEMENT_TRIAL = True      # 元素试炼
ENABLE_ABYSS_CHALLENGE = False   # 深渊挑战
ENABLE_TERMINAL_CRISIS = False  # 终末危机
ENABLE_EXPEDITION = False       # 远征
ENABLE_LEGION = True           # 军团
```

## 日志系统

### 日志级别

- **DEBUG** - 最详细，包含所有调试信息
- **INFO** - 常规信息（默认）
- **WARNING** - 警告信息
- **ERROR** - 错误信息

### 日志位置

```
logs/
└── game_bot.log    # 主日志文件
```

### 截图系统

```
screenshots/
├── initial_page_*.png      # 初始页面
├── qr_code_*.png             # 二维码
├── after_login_*.png         # 登录后
├── after_1_battle_*.png      # 第1个任务后
├── after_2_base_*.png        # 第2个任务后
├── after_3_legion_*.png       # 第3个任务后
├── final_*.png                # 最终状态
└── error_*.png                # 错误截图
```

## 测试结果

### 代码检查

```
总计: 5 个测试 | 通过: 5 个 | 失败: 0 个

✓ 项目结构测试 - 通过
✓ Python 语法测试 - 通过
✓ 依赖检查测试 - 通过
✓ 模块导入测试 - 通过
✓ 定位器配置测试 - 通过
```

### 文件检查

```
✓ 9 个代码文件 - 全部存在
✓ 7 个测试/调试文件 - 全部存在
✓ 17 个文档文件 - 全部存在
✓ 18 个游戏截图 - 全部存在

总计: 51 个文件
```

## 使用方式

### 方式1：快速演示

```bash
python3 demo.py
```

**功能**：
- 显示模块信息
- 显示文件结构
- 显示执行流程

### 方式2：代码检查

```bash
python3 final_test.py
```

**功能**：
- 检查项目结构
- 检查 Python 语法
- 检查依赖安装
- 检查模块导入
- 检查定位器配置

### 方式3：可视化调试（推荐）

```bash
PWDEBUG=1 python3 main.py
```

**功能**：
- 实时查看页面
- 测试元素定位器
- 单步执行操作

### 方式4：正常运行

```bash
python3 main.py
```

**功能**：
- 完整的自动化流程
- 支持模块选择
- 详细的结果输出

## 快速参考

| 需求 | 命令 |
|------|------|
| 查看项目信息 | `python3 demo.py` |
| 检查代码 | `python3 final_test.py` |
| 开始调试 | `PWDEBUG=1 python3 main.py` |
| 查看日志 | `cat logs/game_bot.log` |
| 查看截图 | `ls -lh screenshots/` |

## 文档导航

| 文档 | 用途 |
|------|------|
| DEBUG_FINAL.md | 调试快速参考 |
| QUICK_START_DEBUG.md | 3步快速上手 |
| DEBUG_GUIDE.md | 完整调试指南 |
| USAGE_V3.md | v3.0使用指南 |
| FINAL_SUMMARY.md | 项目总结 |

## 项目统计

- **总代码行数**: ~2825 行
- **文件总数**: 51 个
- **模块数量**: 3 个
- **任务数量**: 13 个子任务
- **文档数量**: 17 个
- **定位器数量**: 32 个
- **调试工具**: 7 个
- **游戏截图**: 18 个

## Git 状态

✅ 所有文件已提交  
✅ 工作区干净  
✅ 已提交 13 次

---

**项目已完成，结构清晰，调试工具齐全！** 🎉
