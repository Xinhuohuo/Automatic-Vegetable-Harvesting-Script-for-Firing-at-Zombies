# 调试准备就绪！

## 快速开始调试

### 方式1：使用调试脚本（最简单）

```bash
# 1. 清理环境
rm -rf logs/* screenshots/*

# 2. 运行调试脚本
python debug.py

# 3. 选择要测试的功能
# 输入：1, 2, 或 3
```

### 方式2：使用 Playwright Inspector（推荐）

```bash
# 1. 清理环境
rm -rf logs/* screenshots/*

# 2. 启用调试模式
PWDEBUG=1 python main.py

# 3. 选择要执行的模块
# 输入：1, 2, 3, 或 all

# 4. 在 Inspector 中查看页面
# 5. 测试定位器
```

### 方式3：使用详细日志

```bash
# 1. 编辑 config.py
LOG_LEVEL = "DEBUG"

# 2. 运行脚本
python main.py

# 3. 实时查看日志
tail -f logs/game_bot.log
```

## 调试工具

### 1. debug.py - 调试脚本

**选项**：
1. 测试登录流程
2. 测试战斗页面（功能测试）
3. 测试战斗页面（元素定位）

**使用**：
```bash
python debug.py
```

### 2. Playwright Inspector

**功能**：
- 实时查看页面结构
- 测试元素定位器
- 单步执行操作
- 检查元素属性

**使用**：
```bash
PWDEBUG=1 python main.py
```

### 3. 日志系统

**查看日志**：
```bash
# 实时查看
tail -f logs/game_bot.log

# 查看错误
grep ERROR logs/game_bot.log

# 查看调试信息
grep DEBUG logs/game_bot.log
```

### 4. 截图系统

**查看截图**：
```bash
ls -lh screenshots/
ls -lt screenshots/ | head -10
```

## 调试文档

| 文档 | 大小 | 说明 |
|------|------|------|
| `DEBUG_STARTER.md` | 3.5K | 调试入门指南（5分钟上手）|
| `DEBUG_QUICKREF.md` | 5.7K | 调试快速参考 |
| `DEBUG_GUIDE.md` | 7.4K | 完整调试指南 |
| `DEBUG_SUMMARY.md` | 5.7K | 调试工具总结 |

## 推荐调试流程

### 初次调试

```bash
# 1. 查看调试入门
cat DEBUG_STARTER.md

# 2. 使用调试脚本
python debug.py

# 3. 选择：1（测试登录）

# 4. 扫码登录

# 5. 查看结果
cat logs/game_bot.log
ls screenshots/
```

### 定位器调试

```bash
# 1. 启用 Inspector
PWDEBUG=1 python main.py

# 2. 选择：1（战斗页面）

# 3. 在 Inspector 中测试定位器

# 4. 找到正确的定位器

# 5. 更新代码
```

### 功能调试

```bash
# 1. 清理环境
rm -rf logs/* screenshots/*

# 2. 编辑 config.py
LOG_LEVEL = "DEBUG"
SLOW_MO = 500

# 3. 运行脚本
python main.py

# 4. 选择模块

# 5. 查看日志
tail -f logs/game_bot.log
```

## 常见问题

### Q: 调试脚本找不到模块？

A: 确保在项目根目录运行：
```bash
cd /workspace
python debug.py
```

### Q: Inspector 没有打开？

A: 检查是否设置了环境变量：
```bash
# Linux/Mac
PWDEBUG=1 python main.py

# Windows PowerShell
$env:PWDEBUG="1"; python main.py
```

### Q: 日志文件在哪？

A: 日志文件在 `logs/` 目录：
```bash
ls -lh logs/
cat logs/game_bot.log
```

### Q: 截图在哪？

A: 截图在 `screenshots/` 目录：
```bash
ls -lh screenshots/
```

### Q: 如何快速定位问题？

A: 使用快速参考文档：
```bash
cat DEBUG_QUICKREF.md
```

## 调试技巧

### 技巧1：慢速执行

编辑 `config.py`：
```python
SLOW_MO = 500  # 增加延迟
```

### 技巧2：保存页面HTML

调试脚本会自动保存 `debug_page.html`，在浏览器中打开查看。

### 技巧3：获取所有按钮

运行调试脚本选择 `3`，会列出所有按钮的文本和类名。

### 技巧4：截图对比

```bash
# 操作前
# 脚本会自动保存 before.png

# 操作后
# 脚本会自动保存 after.png

# 对比两个截图
diff before.png after.png
```

## 调试检查清单

### 调试前
- [ ] 清理日志和截图
- [ ] 配置日志级别
- [ ] 设置合适的延迟
- [ ] 确认测试目标

### 调试中
- [ ] 实时查看日志
- [ ] 保存关键截图
- [ ] 记录问题现象
- [ ] 分析错误信息

### 调试后
- [ ] 整理调试记录
- [ ] 更新代码文档
- [ ] 提交代码
- [ ] 更新配置

## 下一步

1. **选择调试工具**
   - 初次调试：debug.py
   - 定位器调试：PWDEBUG=1
   - 功能调试：LOG_LEVEL=DEBUG

2. **执行调试**
   - 按照文档步骤执行
   - 观察日志输出
   - 检查截图结果

3. **分析问题**
   - 查看错误日志
   - 检查定位器
   - 调整等待时间

4. **修复问题**
   - 更新定位器
   - 添加错误处理
   - 优化代码逻辑

5. **重新测试**
   - 重复步骤1-4

## 需要帮助？

查看文档：
- `DEBUG_STARTER.md` - 快速入门
- `DEBUG_GUIDE.md` - 完整指南
- `DEBUG_QUICKREF.md` - 快速参考

---

**调试工具已准备就绪，开始调试吧！**
