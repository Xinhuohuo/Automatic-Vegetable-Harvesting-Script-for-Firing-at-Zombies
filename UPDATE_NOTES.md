# 向僵尸开炮自动化脚本 - 更新说明

## 界面分析总结

根据游戏截图分析，已识别出以下界面和功能模块：

### 主要界面

1. **基地界面** - 游戏主界面
   - 包含：历练、远征、军团等入口
   - 功能导航中心

2. **历练大厅** - 主要挑战活动入口
   - 寰球救援
   - 深渊挑战
   - 元素试炼
   - 核心试炼
   - 终末危机

3. **战斗界面** - 实际战斗场景
   - 自动战斗按钮
   - 加速按钮
   - 技能释放

4. **远征界面** - 远征玩法
5. **军团界面** - 军团玩法

### 已实现的功能

根据分析，已更新和实现了以下功能模块：

1. **登录处理** (`login_handler.py`)
   - 扫码登录等待
   - 登录状态检测
   - 导航到基地界面

2. **寰球救援** (`global_rescue_handler.py`)
   - 进入寰球救援
   - 自动开始战斗
   - 自动战斗开启
   - 加速功能
   - 战斗结果处理

3. **元素试炼** (`element_trial_handler.py`)
   - 进入元素试炼
   - **挂机奖励领取**（核心功能）
   - 核心试炼进入
   - 自动挑战

4. **配置管理** (`config.py`)
   - 灵活的任务配置
   - 可启用/禁用各个功能
   - 详细的任务参数配置

5. **元素定位器** (`selectors.py`)
   - 基于实际界面的定位器
   - 支持多种定位方式
   - 完善的备选定位器

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. 配置任务（可选）

编辑 `config.py` 文件，启用/禁用任务：

```python
# 启用的任务
ENABLE_GLOBAL_RESCUE = True      # 寰球救援
ENABLE_ELEMENT_TRIAL = True      # 元素试炼（包含挂机奖励）
ENABLE_ABYSS_CHALLENGE = False   # 深渊挑战（默认关闭）
ENABLE_TERMINAL_CRISIS = False  # 终末危机（默认关闭）
ENABLE_EXPEDITION = False       # 远征（默认关闭）
ENABLE_LEGION = False           # 军团（默认关闭）
```

### 3. 运行脚本

```bash
# 方式1：直接运行
python main.py

# 方式2：使用启动脚本
# Linux/Mac
bash run.sh

# Windows
run.bat
```

## 核心功能说明

### 1. 寰球救援自动战斗

**功能：**
- 自动进入寰球救援
- 自动开始战斗
- 开启自动战斗
- 开启加速
- 自动处理战斗结果

**配置：**
```python
GLOBAL_RESCUE_CONFIG = {
    "max_rounds": 10,      # 最大战斗轮次
    "auto_battle": True,   # 自动战斗
    "use_speed_up": True,  # 使用加速
}
```

### 2. 元素试炼 - 挂机奖励领取

**功能：**
- 进入元素试炼
- **自动领取挂机奖励**
- 进入核心试炼
- 自动挑战

**配置：**
```python
ELEMENT_TRIAL_CONFIG = {
    "collect_idle_rewards": True,  # 领取挂机奖励
    "core_trial": {
        "enabled": True,           # 启用核心试炼
        "auto_challenge": True,    # 自动挑战
        "max_challenges": 5,       # 最大挑战次数
    },
}
```

## 脚本执行流程

```
1. 启动浏览器
   ↓
2. 打开游戏登录页面
   ↓
3. 显示二维码，等待用户扫码
   ↓
4. 检测登录成功
   ↓
5. 导航到基地界面
   ↓
6. 按配置顺序执行任务：
   - 寰球救援
   - 元素试炼（包含挂机奖励）
   - 其他任务...
   ↓
7. 保存截图和日志
   ↓
8. 关闭浏览器
```

## 日志和截图

### 日志文件

所有操作日志会保存到：`logs/game_bot.log`

日志包含：
- 详细操作步骤
- 错误信息
- 调试信息

### 截图文件

关键操作截图会保存到：`screenshots/`

截图命名规则：
- `initial_page_*.png` - 初始页面
- `qr_code_*.png` - 二维码页面
- `after_login_*.png` - 登录后
- `base_interface_*.png` - 基地界面
- `after_1_global_rescue_*.png` - 第1个任务完成后
- `after_2_element_trial_*.png` - 第2个任务完成后
- `final_*.png` - 最终状态
- `error_*.png` - 错误截图

## 调试技巧

### 1. 查看日志

```bash
# 实时查看日志
tail -f logs/game_bot.log

# 查看错误日志
grep ERROR logs/game_bot.log
```

### 2. 查看截图

```bash
# 查看所有截图
ls -lh screenshots/

# 查看最新截图
ls -lt screenshots/ | head -10
```

### 3. 使用调试模式

```bash
# 启用 Playwright 调试器
PWDEBUG=1 python main.py
```

调试器功能：
- 查看页面结构
- 实时选择元素
- 测试定位器
- 单步执行操作

### 4. 调整延迟

如果脚本执行太快，可以增加延迟：

```python
# config.py
SLOW_MO = 200  # 从100增加到200毫秒
```

## 常见问题

### Q1: 找不到某个元素？

**解决方案：**
1. 查看截图，确认元素是否存在
2. 使用 `PWDEBUG=1` 调试模式
3. 更新 `selectors.py` 中的定位器
4. 增加等待时间

### Q2: 扫码登录后没有自动继续？

**解决方案：**
1. 确认是否真的登录成功（查看页面内容）
2. 检查日志中的登录检测信息
3. 手动点击"基地"或"历练"等按钮
4. 增加 `LOGIN_TIMEOUT` 超时时间

### Q3: 任务执行失败？

**解决方案：**
1. 查看日志中的错误信息
2. 检查错误截图
3. 确认游戏界面是否有变化
4. 先只运行一个任务测试

### Q4: 挂机奖励没有领取？

**解决方案：**
1. 确认是否真的有可领取的挂机奖励
2. 检查元素试炼界面
3. 更新挂机奖励按钮的定位器
4. 手动点击领取按钮查看文字

## 配置说明

### 全局配置

```python
# config.py

# 浏览器配置
HEADLESS = False        # 是否无头模式（显示/隐藏浏览器）
SLOW_MO = 100           # 操作延迟（毫秒）

# 超时配置
TIMEOUT = 30000         # 默认超时（30秒）
LOGIN_TIMEOUT = 300000  # 登录超时（5分钟）

# 截图配置
SAVE_SCREENSHOTS = True # 是否保存截图
```

### 任务配置

每个任务都有独立的配置，可以根据需要调整：

```python
# 启用/禁用任务
ENABLE_GLOBAL_RESCUE = True
ENABLE_ELEMENT_TRIAL = True
# ...

# 详细配置
GLOBAL_RESCUE_CONFIG = {
    "max_rounds": 10,      # 调整战斗轮次
    "auto_battle": True,   # 是否自动战斗
    "use_speed_up": True,  # 是否使用加速
}
```

## 扩展开发

### 添加新任务

1. 创建新的处理器类（参考 `element_trial_handler.py`）
2. 在 `config.py` 中添加配置
3. 在 `main.py` 中调用新处理器

示例：

```python
# 1. 创建 abyss_challenge_handler.py
class AbyssChallengeHandler:
    def __init__(self, page):
        self.page = page
    
    def execute(self):
        # 实现深渊挑战逻辑
        pass

# 2. 在 config.py 添加
ENABLE_ABYSS_CHALLENGE = True
ABYSS_CHALLENGE_CONFIG = {...}

# 3. 在 main.py 添加
elif task_name == "深渊挑战":
    handler = AbyssChallengeHandler(self.page)
    handler.execute()
```

## 定时运行

### Linux/Mac (crontab)

```bash
# 编辑 crontab
crontab -e

# 添加定时任务（每天早上8点运行）
0 8 * * * cd /workspace && python main.py
```

### Windows (任务计划程序)

1. 打开"任务计划程序"
2. 创建基本任务
3. 设置触发器（每天、定时）
4. 操作：启动程序 `python.exe`，参数 `main.py`
5. 起始于：`C:\workspace`

## 注意事项

1. **首次运行**：需要手动扫码登录
2. **定位器**：根据实际界面调整定位器
3. **界面更新**：游戏更新可能需要重新配置
4. **合理使用**：避免频繁自动化操作
5. **风险提示**：可能违反游戏服务条款

## 性能优化

1. **减少延迟**：调整 `SLOW_MO` 参数
2. **无头模式**：设置 `HEADLESS = True` 提高速度
3. **禁用截图**：设置 `SAVE_SCREENSHOTS = False`
4. **优化定位器**：使用更高效的定位方式

## 免责声明

本脚本仅供学习交流使用，使用本脚本可能违反游戏服务条款，请自行承担风险。

---

**版本**: v2.0 (基于实际界面分析更新)
**更新日期**: 2024-02-24
