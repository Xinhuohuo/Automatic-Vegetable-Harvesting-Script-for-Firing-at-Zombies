# 快速参考指南

## 一分钟快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt
playwright install chromium

# 2. 运行测试脚本（推荐先运行）
python test.py

# 3. 配置元素定位器（根据测试结果修改）
# 编辑 selectors.py 和各 handler 文件

# 4. 运行主脚本
python main.py
```

## 常用命令

### 运行脚本

```bash
# Linux/Mac
bash run.sh

# Windows
run.bat

# 跨平台
python main.py
```

### 调试模式

```bash
# Linux/Mac
PWDEBUG=1 python main.py

# Windows (PowerShell)
$env:PWDEBUG="1"; python main.py

# Windows (CMD)
set PWDEBUG=1 && python main.py
```

### 测试脚本

```bash
# 测试登录页面
python test.py
# 选择选项 1

# 测试元素定位器（需要先登录）
python test.py
# 选择选项 2
```

## 配置文件位置

| 配置项 | 文件 |
|--------|------|
| 全局配置 | `config.py` |
| 元素定位器 | `selectors.py` |
| 环境变量 | `.env`（复制自 .env.example） |

## 日志和截图

| 类型 | 位置 |
|------|------|
| 日志文件 | `logs/game_bot.log` |
| 截图文件 | `screenshots/*.png` |

## 关键代码位置

| 功能 | 文件:行号 |
|------|-----------|
| 主程序入口 | `main.py:main()` |
| 登录处理 | `login_handler.py:LoginHandler` |
| 日常奖励 | `daily_rewards_handler.py:DailyRewardsHandler` |
| 环球救援 | `global_rescue_handler.py:GlobalRescueHandler` |

## 快速配置

### 启用/禁用功能

编辑 `config.py`:

```python
ENABLE_DAILY_REWARDS = True   # 日常奖励
ENABLE_GLOBAL_RESCUE = True   # 环球救援
```

### 调整延迟

```python
SLOW_MO = 100  # 增加延迟（毫秒）
```

### 修改游戏链接

```python
GAME_URL = "https://your-game-url.com"
```

## 元素定位器配置示例

### 示例1：定位按钮

```python
# daily_rewards_handler.py
if self.page.is_visible("text=日常奖励", timeout=5000):
    self.page.click("text=日常奖励")
    return True
```

### 示例2：定位多个元素

```python
buttons = self.page.query_selector_all("button:has-text('领取')")
for btn in buttons:
    if btn.is_visible():
        btn.click()
```

## 故障排除

### 问题：找不到元素

```bash
# 1. 运行测试脚本
python test.py

# 2. 使用调试模式
PWDEBUG=1 python main.py

# 3. 检查截图
ls screenshots/
```

### 问题：依赖安装失败

```bash
# 使用国内镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 或
pip install playwright
playwright install chromium
```

### 问题：浏览器无法启动

```bash
# 重新安装浏览器
playwright install chromium --force
```

## 定位器语法快速参考

### 文本定位

```python
text=按钮文字
text=开始游戏
```

### CSS 选择器

```python
.class-name
#id-name
button.btn-primary
```

### XPath

```python
//button[contains(text(), '确定')]
//div[@class='container']
```

### 组合定位

```python
button:has-text('确定')
div.container > button
button[type='submit'][value='登录']
```

## 常用 Playwright 方法

```python
# 等待元素
page.wait_for_selector("selector")
page.wait_for_timeout(1000)  # 等待1秒

# 检查元素
page.is_visible("selector")
page.is_enabled("selector")

# 点击元素
page.click("selector")

# 输入文本
page.fill("selector", "text")

# 获取文本
text = page.text_content("selector")

# 截图
page.screenshot(path="screenshot.png")
```

## 性能优化

1. **减少不必要的等待**
   - 使用 `wait_for_selector` 而不是 `sleep`

2. **重用浏览器上下文**
   - 避免频繁创建和关闭浏览器

3. **禁用不必要的功能**
   - 无头模式可提高速度：`HEADLESS = True`

## 安全建议

1. 不要在代码中硬编码敏感信息
2. 使用环境变量存储配置
3. 定期更新依赖包
4. 不要分享截图中的敏感信息

## 更多资源

- [Playwright 官方文档](https://playwright.dev/python/)
- [Python 官方文档](https://docs.python.org/)
- 项目 `USAGE.md` - 详细使用说明
- 项目 `FILES.md` - 文件结构说明
