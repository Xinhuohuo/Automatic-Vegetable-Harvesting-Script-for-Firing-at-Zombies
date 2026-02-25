# 调试快速参考

## 快速开始调试

### 1. 清理环境

```bash
rm -rf logs/* screenshots/*
mkdir -p logs screenshots
```

### 2. 启用调试模式

```bash
# 方式1：使用 Playwright Inspector（推荐）
PWDEBUG=1 python main.py

# 方式2：使用调试脚本
python debug.py

# 方式3：详细日志模式
# 编辑 config.py: LOG_LEVEL = "DEBUG"
python main.py
```

## 调试工具

### 工具1：Playwright Inspector

**启动方式**:
```bash
PWDEBUG=1 python main.py
```

**功能**:
- 实时查看页面结构
- 测试元素定位器
- 单步执行操作
- 检查元素属性

### 工具2：调试脚本

**启动方式**:
```bash
python debug.py
```

**选项**:
1. 测试登录流程
2. 测试战斗页面（功能测试）
3. 测试战斗页面（元素定位）

### 工具3：日志查看

**实时查看**:
```bash
tail -f logs/game_bot.log
```

**查看错误**:
```bash
grep ERROR logs/game_bot.log
```

**查看特定模块**:
```bash
grep "战斗页面" logs/game_bot.log
```

## 常用调试命令

### 检查页面元素

```python
# 检查元素是否存在
if page.is_visible("text=快速巡逻", timeout=3000):
    logger.info("元素存在")

# 查找所有按钮
buttons = page.query_selector_all("button")
logger.info(f"找到 {len(buttons)} 个按钮")

# 获取元素文本
text = page.text_content("text=快速巡逻")
logger.info(f"元素文本: {text}")
```

### 等待元素

```python
# 等待元素出现
page.wait_for_selector("text=快速巡逻", timeout=5000)

# 等待页面加载完成
page.wait_for_load_state("networkidle", timeout=30000)

# 等待特定条件
page.wait_for_function("document.readyState === 'complete'")
```

### 获取页面信息

```python
# 获取当前URL
url = page.url

# 获取页面标题
title = page.title()

# 获取页面HTML
html = page.content()

# 获取所有可点击元素
clickable = page.query_selector_all("button, [onclick], [role='button']")
```

## 常见问题快速解决

### 问题1：元素找不到

```python
# 尝试多个定位器
selectors = [
    "text=快速巡逻",           # 文本
    ".patrol-btn",               # 类名
    "[data-id='patrol']",        # 属性
    "//button[text()='快速巡逻']",  # XPath
]

for selector in selectors:
    if page.is_visible(selector, timeout=2000):
        page.click(selector)
        break
```

### 问题2：点击没反应

```python
# 强制点击
page.click("text=快速巡逻", force=True)

# 或先等待元素可点击
page.wait_for_selector("text=快速巡逻", state="visible")
page.click("text=快速巡逻")
```

### 问题3：加载超时

```python
# 增加超时时间
page.goto(url, timeout=60000)

# 或等待特定条件
page.wait_for_load_state("networkidle", timeout=60000)
```

### 问题4：面板无法关闭

```python
# 尝试多种关闭方式
# 方式1：点击关闭按钮
page.click("text=关闭")

# 方式2：按ESC键
page.keyboard.press("Escape")

# 方式3：刷新页面
page.reload()
```

## 定位器选择优先级

```
1. 文本定位（最稳定）
   text=快速巡逻

2. 属性定位
   [data-id="patrol"]
   [aria-label="快速巡逻"]

3. CSS类名
   .patrol-btn
   button.patrol

4. XPath
   //button[contains(text(), '快速巡逻')]
```

## 调试技巧

### 技巧1：截图对比

```python
# 操作前截图
page.screenshot(path="before.png")

# 执行操作
page.click("text=快速巡逻")

# 等待
time.sleep(2)

# 操作后截图
page.screenshot(path="after.png")
```

### 技巧2：保存页面HTML

```python
# 保存页面便于分析
html = page.content()
with open("page.html", "w", encoding="utf-8") as f:
    f.write(html)
```

### 技巧3：打印元素属性

```python
# 获取元素属性
element = page.query_selector("text=快速巡逻")
if element:
    class_name = element.get_attribute("class")
    inner_text = element.inner_text()
    logger.info(f"class: {class_name}, text: {inner_text}")
```

### 技巧4：使用断点

```python
# 在代码中添加断点
import pdb

def some_function():
    result = do_something()
    pdb.set_trace()  # 暂停执行
    print(result)
```

## 配置调整

### 调试配置

```python
# config.py

# 显示浏览器窗口
HEADLESS = False

# 减慢操作速度
SLOW_MO = 500

# 增加日志详细程度
LOG_LEVEL = "DEBUG"

# 增加超时时间
TIMEOUT = 60000
```

### 性能配置

```python
# 运行配置
HEADLESS = True
SLOW_MO = 0
LOG_LEVEL = "WARNING"
TIMEOUT = 30000
```

## 日志级别

```python
DEBUG   # 最详细，所有信息
INFO    # 常规信息（默认）
WARNING # 警告信息
ERROR   # 只显示错误
```

## 截图文件命名规范

```
initial_page_*.png      # 初始页面
qr_code_*.png           # 二维码
after_login_*.png       # 登录后
debug_*.png             # 调试截图
error_*.png             # 错误截图
```

## 推荐调试流程

1. **清理环境**
   ```bash
   rm -rf logs/* screenshots/*
   ```

2. **选择调试工具**
   - PWDEBUG=1: 查看页面结构
   - debug.py: 功能测试
   - LOG_LEVEL=DEBUG: 详细日志

3. **执行测试**
   - 选择单个模块
   - 观察日志输出
   - 检查截图

4. **分析问题**
   - 查看错误日志
   - 检查定位器
   - 调整等待时间

5. **修复问题**
   - 更新定位器
   - 添加错误处理
   - 优化代码

6. **重新测试**
   - 重复步骤1-5

## 调试记录模板

```
日期: 2024-02-24
模块: 战斗页面
功能: 快速巡逻

问题描述:
- 找不到"快速巡逻"按钮
- 日志显示元素定位失败

解决方法:
- 使用 PWDEBUG=1 检查页面
- 发现按钮实际文本是"巡逻"
- 更新定位器为 "text=巡逻"

测试结果: 成功

备注:
- 需要检查其他按钮的文本
```

---

**快速调试，祝您顺利！**
