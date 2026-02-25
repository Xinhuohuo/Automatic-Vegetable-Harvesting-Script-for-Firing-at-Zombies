# 脚本调试指南

## 调试前的准备

### 1. 检查环境

```bash
# 检查 Python 版本
python --version

# 检查依赖是否安装
pip list | grep playwright

# 检查浏览器是否安装
playwright install --dry-run chromium
```

### 2. 清理之前的日志和截图

```bash
# 清理日志
rm -rf logs/*

# 清理截图
rm -rf screenshots/*

# 创建新目录
mkdir -p logs screenshots
```

## 调试方法

### 方法1：启用 Playwright 调试模式（推荐）

```bash
# Linux/Mac
PWDEBUG=1 python main.py

# Windows (PowerShell)
$env:PWDEBUG="1"; python main.py

# Windows (CMD)
set PWDEBUG=1 && python main.py
```

**功能**：
- 自动打开 Playwright Inspector
- 可以实时查看页面结构
- 可以测试元素定位器
- 可以单步执行操作

### 方法2：增加日志详细程度

编辑 `config.py`：

```python
# 修改日志级别
LOG_LEVEL = "DEBUG"  # 从 INFO 改为 DEBUG

# 增加延迟，便于观察
SLOW_MO = 500  # 从 100 增加到 500 毫秒
```

### 方法3：禁用无头模式

编辑 `config.py`：

```python
# 确保显示浏览器窗口
HEADLESS = False

# 最大化窗口（在 main.py 中）
# self.browser.launch(headless=False, args=['--start-maximized'])
```

### 方法4：单独测试每个模块

编辑 `config.py` 或在运行时选择单个模块：

```bash
python main.py
# 只输入：1  （只测试战斗页面）
```

## 调试步骤

### 步骤1：测试登录流程

```bash
# 运行脚本，只测试登录
# 在 main.py 中临时注释掉模块执行
```

**检查点**：
1. 浏览器是否正常启动
2. 游戏页面是否正确加载
3. 二维码是否显示
4. 扫码后是否自动继续

### 步骤2：测试单个模块

```bash
python main.py
# 选择：1 （只测试战斗页面）
```

**检查点**：
1. 能否找到对应按钮
2. 点击是否生效
3. 是否出现错误
4. 日志记录是否完整

### 步骤3：查看日志

```bash
# 实时查看日志
tail -f logs/game_bot.log

# 查看错误日志
grep ERROR logs/game_bot.log

# 查看特定模块的日志
grep "战斗页面" logs/game_bot.log
```

### 步骤4：查看截图

```bash
# 查看所有截图
ls -lh screenshots/

# 查看最新截图
ls -lt screenshots/ | head -10

# 查看特定截图
open screenshots/initial_page_*.png  # Mac
# 或
xdg-open screenshots/initial_page_*.png  # Linux
```

## 常见问题调试

### 问题1：找不到元素

**调试方法**：

1. 使用 PWDEBUG=1 模式
2. 在 Inspector 中查看页面结构
3. 测试不同的定位器
4. 查看截图确认元素位置

**解决方法**：

编辑对应的模块文件，更新定位器：

```python
# 例如：battle_page.py
# 尝试多个定位器
selectors = [
    "text=快速巡逻",  # 文本定位
    ".patrol-btn",     # CSS类名
    "[data-id='patrol']",  # 属性定位
]
```

### 问题2：点击没有反应

**调试方法**：

1. 确认元素是否可见：`is_visible()`
2. 确认元素是否可点击：`is_enabled()`
3. 增加等待时间
4. 尝试强制点击：`click(force=True)`

**解决方法**：

```python
# 添加等待
self.page.wait_for_selector("text=快速巡逻", timeout=5000)
self.page.click("text=快速巡逻")

# 或使用 force=True
self.page.click("text=快速巡逻", force=True)
```

### 问题3：页面加载超时

**调试方法**：

1. 增加超时时间
2. 检查网络连接
3. 使用页面加载事件

**解决方法**：

```python
# config.py
TIMEOUT = 60000  # 从 30000 增加到 60000

# 或在代码中
self.page.wait_for_load_state("networkidle", timeout=60000)
```

### 问题4：面板打开后无法关闭

**调试方法**：

1. 查找关闭按钮的不同定位器
2. 使用页面刷新关闭面板
3. 添加多个关闭尝试

**解决方法**：

```python
# 尝试多种关闭方式
close_selectors = [
    "text=关闭",
    "text=X",
    ".close-btn",
    "[aria-label='close']",
]

for selector in close_selectors:
    try:
        if self.page.is_visible(selector, timeout=2000):
            self.page.click(selector)
            break
    except:
        pass

# 如果都不行，按ESC键
self.page.keyboard.press("Escape")
```

## 调试技巧

### 技巧1：添加断点

在代码中添加断点，暂停执行：

```python
import pdb

def execute(self):
    logger.info("开始执行")
    pdb.set_trace()  # 暂停执行
    # 继续执行...
```

### 技巧2：添加调试输出

在关键位置添加打印语句：

```python
def quick_patrol(self):
    logger.info("开始快速巡逻")
    
    # 调试输出
    current_url = self.page.url
    logger.debug(f"当前URL: {current_url}")
    
    # 查找按钮
    if self.page.is_visible("text=快速巡逻", timeout=3000):
        logger.info("找到快速巡逻按钮")
    else:
        logger.warning("未找到快速巡逻按钮")
```

### 技巧3：保存页面HTML

```python
# 保存当前页面HTML
html = self.page.content()
with open("debug_page.html", "w", encoding="utf-8") as f:
    f.write(html)
logger.info("页面HTML已保存到 debug_page.html")
```

### 技巧4：获取所有可点击元素

```python
# 获取所有按钮
buttons = self.page.query_selector_all("button")
logger.info(f"找到 {len(buttons)} 个按钮")

for i, btn in enumerate(buttons):
    text = btn.text_content()
    logger.debug(f"按钮 {i+1}: {text}")
```

## 调试后的优化

### 优化1：调整等待时间

根据调试结果，优化等待时间：

```python
# 减少不必要的等待
time.sleep(1)  # 从 2 减少到 1

# 增加关键等待
self.page.wait_for_selector("text=战斗", timeout=5000)
```

### 优化2：更新定位器

使用最稳定的定位器：

```python
# 优先使用文本定位
"text=快速巡逻"  # 简单直观

# 其次使用CSS类名
".patrol-btn"

# 最后使用XPath
"//button[contains(text(), '快速巡逻')]"
```

### 优化3：添加错误重试

```python
def click_element(self, selector, max_retries=3):
    """点击元素，支持重试"""
    for i in range(max_retries):
        try:
            if self.page.is_visible(selector, timeout=3000):
                self.page.click(selector)
                return True
        except:
            logger.warning(f"第 {i+1} 次尝试失败")
            time.sleep(1)
    return False
```

## 调试记录模板

建议记录每次调试的信息：

```
调试日期: 2024-02-24
调试人员: your_name

测试模块: 战斗页面
测试内容: 快速巡逻功能

发现问题:
- 快速巡逻按钮定位不正确
- 点击后没有反应

解决方法:
- 更新定位器为 "text=快速巡逻"
- 增加等待时间到 2 秒

测试结果: 成功

备注: 需要继续测试其他功能
```

## 推荐调试流程

1. **清理环境**
   ```bash
   rm -rf logs/* screenshots/*
   ```

2. **启用调试模式**
   ```bash
   PWDEBUG=1 python main.py
   ```

3. **选择单个模块**
   ```
   请选择: 1
   ```

4. **实时查看日志**
   ```bash
   tail -f logs/game_bot.log
   ```

5. **分析问题**
   - 查看日志错误
   - 检查截图
   - 使用 Inspector 测试定位器

6. **修复问题**
   - 更新定位器
   - 调整等待时间
   - 添加错误处理

7. **重新测试**
   - 重复步骤1-6

## 注意事项

1. **保持耐心**：调试可能需要多次尝试
2. **记录问题**：详细记录每次调试的问题和解决方法
3. **逐步测试**：先测试单个功能，再测试整个模块
4. **查看日志**：日志是最好的调试信息来源
5. **保存截图**：截图可以帮助分析问题

---

**祝您调试顺利！**
