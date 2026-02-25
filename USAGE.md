# 使用说明

## 快速开始

### 1. 安装依赖

```bash
# 安装 Python 依赖
pip install -r requirements.txt

# 安装 Playwright 浏览器
playwright install chromium
```

### 2. 运行脚本

```bash
python main.py
```

## 配置说明

### 方法一：直接修改 config.py

编辑 `config.py` 文件，修改以下配置项：

```python
# 游戏链接
GAME_URL = "https://www.wanyiwan.top/game/xjskp2060170000353846"

# 是否无头模式（false = 显示浏览器窗口）
HEADLESS = False

# 操作延迟（毫秒），用于调试
SLOW_MO = 100

# 是否启用各功能
ENABLE_DAILY_REWARDS = True  # 日常奖励
ENABLE_GLOBAL_RESCUE = True  # 环球救援
```

### 方法二：使用环境变量

1. 复制 `.env.example` 为 `.env`
2. 编辑 `.env` 文件修改配置

## 元素定位配置

**重要：** 由于无法直接访问游戏页面，脚本中的元素定位器需要您根据实际页面进行配置。

### 如何配置元素定位器

#### 步骤1：使用浏览器开发者工具

1. 打开游戏页面
2. 按 `F12` 打开开发者工具
3. 点击"元素选择器"（Ctrl+Shift+C）
4. 点击页面上的按钮/元素
5. 查看元素的 HTML 结构

#### 步骤2：更新 selectors.py

根据步骤1获取的信息，更新 `selectors.py` 文件中的定位器。

#### 步骤3：更新各模块中的代码

在以下文件中，取消注释并修改对应的定位代码：
- `login_handler.py` - 登录相关定位
- `daily_rewards_handler.py` - 日常奖励定位
- `global_rescue_handler.py` - 环球救援定位

### 示例：配置日常奖励按钮

假设您在开发者工具中发现按钮的HTML是：

```html
<button class="btn-daily-reward" data-action="daily">日常奖励</button>
```

则可以在 `daily_rewards_handler.py` 中修改：

```python
def find_and_click_daily_rewards(self):
    logger.info("查找日常奖励入口...")

    # 方式1：通过CSS类名定位
    if self.page.is_visible(".btn-daily-reward", timeout=5000):
        self.page.click(".btn-daily-reward")
        logger.info("已点击日常奖励按钮")
        return True

    # 方式2：通过文本定位
    if self.page.is_visible("text=日常奖励", timeout=5000):
        self.page.click("text=日常奖励")
        logger.info("已点击日常奖励按钮")
        return True

    return False
```

## 登录流程

脚本会自动执行以下步骤：

1. 打开游戏登录页面
2. 等待二维码显示
3. **提示您扫码登录**（您需要手动扫码）
4. 检测到登录成功后自动继续
5. 执行配置的任务

## 截图功能

脚本会在关键节点自动保存截图到 `screenshots/` 目录：

- `initial_page_*.png` - 初始页面
- `qr_code_*.png` - 二维码页面
- `after_login_*.png` - 登录后
- `after_daily_rewards_*.png` - 日常奖励后
- `after_global_rescue_*.png` - 环球救援后
- `final_*.png` - 最终状态

这些截图可以帮助您调试和验证脚本执行情况。

## 调试技巧

### 1. 查看日志

所有操作日志会输出到：
- 控制台（实时显示）
- `logs/game_bot.log` 文件（持久保存）

### 2. 调整延迟

如果脚本执行太快导致操作失败，可以增加延迟：

```python
# 在代码中添加 sleep
import time
time.sleep(2)  # 等待2秒
```

或修改配置：

```python
SLOW_MO = 200  # 增加到200毫秒
```

### 3. 逐步调试

可以在 `main.py` 中注释掉部分任务，只测试一个功能：

```python
# 只测试日常奖励
if Config.ENABLE_DAILY_REWARDS:
    daily_rewards = DailyRewardsHandler(self.page)
    daily_rewards.execute()

# 注释掉环球救援
# if Config.ENABLE_GLOBAL_RESCUE:
#     global_rescue = GlobalRescueHandler(self.page)
#     global_rescue.execute()
```

### 4. 使用 Playwright Inspector

Playwright 提供了一个强大的调试工具：

```bash
# 在代码中添加
PWDEBUG=1 python main.py
```

这会打开 Playwright Inspector，您可以：
- 查看页面结构
- 实时选择元素
- 测试定位器
- 单步执行操作

## 常见问题

### Q: 找不到某个元素怎么办？

A:
1. 检查页面是否完全加载（增加等待时间）
2. 使用 Playwright Inspector 测试定位器
3. 尝试不同的定位方式（CSS、XPath、文本）
4. 查看截图确认元素是否在页面上

### Q: 点击操作没有反应？

A:
1. 确认元素可见（使用 `is_visible()` 检查）
2. 尝试等待元素可点击
3. 使用 `force=True` 强制点击
4. 检查是否有其他元素遮挡

### Q: 如何处理弹窗和提示？

A:
在操作前添加弹窗关闭逻辑：

```python
# 检查并关闭弹窗
if self.page.is_visible("text=确认", timeout=2000):
    self.page.click("text=确认")
```

### Q: 脚本运行后浏览器马上关闭？

A:
设置 `HEADLESS=False`，查看是否有错误信息，并检查日志文件。

## 注意事项

1. **首次运行**：需要手动扫码登录，之后脚本会等待登录成功
2. **页面变化**：如果游戏更新，元素定位可能需要重新配置
3. **网络延迟**：根据实际情况调整等待时间
4. **封号风险**：请合理使用，避免频繁自动化操作
5. **数据安全**：不要在代码中硬编码账号密码等敏感信息

## 进阶功能

### 添加新的自动化任务

1. 创建新的处理器类（参考 `daily_rewards_handler.py`）
2. 在 `main.py` 中调用新的处理器
3. 在 `config.py` 中添加配置开关

### 定时执行

使用系统定时任务（如 crontab）或 Windows 任务计划程序，定时运行脚本。

### 多账号支持

通过配置文件管理多个账号，循环执行自动化任务。

## 技术支持

如遇到问题，请：
1. 查看 `logs/game_bot.log` 日志文件
2. 检查 `screenshots/` 目录下的截图
3. 使用 PWDEBUG=1 调试模式运行
4. 确认元素定位器配置正确

## 免责声明

本脚本仅供学习交流使用，使用本脚本可能违反游戏服务条款，请自行承担风险。
