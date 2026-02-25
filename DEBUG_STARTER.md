# 调试入门指南 - 5分钟快速上手

## 第一步：清理环境（1分钟）

```bash
# 清理旧日志和截图
rm -rf logs/* screenshots/*
```

## 第二步：启用调试模式（1分钟）

### 方式1：使用调试脚本（推荐）

```bash
python debug.py
```

选择：
- `1` - 测试登录流程
- `2` - 测试战斗页面功能
- `3` - 测试战斗页面元素定位

### 方式2：使用 Playwright Inspector

```bash
PWDEBUG=1 python main.py
```

### 方式3：详细日志模式

编辑 `config.py`：
```python
LOG_LEVEL = "DEBUG"
```

然后运行：
```bash
python main.py
```

## 第三步：执行测试（2分钟）

### 测试1：登录流程

```bash
python debug.py
# 选择：1
```

**检查点**：
1. 浏览器是否正常启动
2. 游戏页面是否加载
3. 二维码是否显示
4. 扫码后是否自动继续

### 测试2：战斗页面

```bash
python debug.py
# 选择：2
```

**检查点**：
1. 能否找到任务按钮
2. 能否找到快速巡逻按钮
3. 点击是否生效
4. 是否有错误提示

### 测试3：元素定位

```bash
python debug.py
# 选择：3
```

**检查点**：
1. 所有定位器是否正确
2. 哪些定位器有效
3. 哪些定位器需要调整

## 第四步：查看结果（1分钟）

### 查看日志

```bash
# 实时查看
tail -f logs/game_bot.log

# 查看错误
grep ERROR logs/game_bot.log

# 查看调试信息
grep DEBUG logs/game_bot.log
```

### 查看截图

```bash
# 列出所有截图
ls -lh screenshots/

# 查看最新截图
ls -lt screenshots/ | head -5
```

## 常见问题快速解决

### 问题1：找不到元素

**快速解决**：
```bash
# 1. 启用 Inspector
PWDEBUG=1 python main.py

# 2. 在 Inspector 中测试定位器
# 3. 找到正确的定位器
# 4. 更新对应的模块文件
```

### 问题2：点击没反应

**快速解决**：
```python
# 在代码中添加强制点击
page.click("text=快速巡逻", force=True)
```

### 问题3：加载超时

**快速解决**：
```python
# config.py
TIMEOUT = 60000  # 增加到60秒
```

## 调试技巧

### 技巧1：慢速执行

```python
# config.py
SLOW_MO = 500  # 每次操作间隔500毫秒
```

### 技巧2：查看页面HTML

```bash
# 自动生成 debug_page.html
# 在浏览器中打开查看页面结构
```

### 技巧3：获取所有按钮

运行调试脚本选择 `3`，会列出所有按钮的文本和类名。

## 下一步

根据测试结果：

1. **如果成功**：继续测试其他模块
2. **如果失败**：
   - 查看日志错误信息
   - 检查截图确认问题
   - 更新定位器
   - 重新测试

## 推荐调试流程

```
1. 清理环境 (rm -rf logs/* screenshots/*)
   ↓
2. 启用调试 (python debug.py)
   ↓
3. 选择测试 (输入 1, 2, 或 3)
   ↓
4. 扫码登录 (30秒内完成）
   ↓
5. 观察执行 (查看日志和截图）
   ↓
6. 分析问题 (检查错误日志）
   ↓
7. 修复问题 (更新定位器）
   ↓
8. 重新测试 (重复步骤1-7）
```

## 快速参考

| 问题 | 解决方法 |
|------|----------|
| 找不到元素 | PWDEBUG=1 查看页面结构 |
| 点击没反应 | force=True 强制点击 |
| 加载超时 | 增加 TIMEOUT 值 |
| 面板关不掉 | 尝试按 ESC 键 |
| 看不清操作 | 增加 SLOW_MO 值 |

## 调试完成后

1. **恢复配置**：
   ```python
   # config.py
   LOG_LEVEL = "INFO"
   SLOW_MO = 100
   ```

2. **清理环境**：
   ```bash
   rm -rf logs/* screenshots/*
   ```

3. **正常运行**：
   ```bash
   python main.py
   ```

---

**5分钟快速上手，祝调试顺利！**
