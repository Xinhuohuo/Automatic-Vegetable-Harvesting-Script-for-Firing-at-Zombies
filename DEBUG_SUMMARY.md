# 调试工具总结

## 调试工具列表

### 1. debug.py - 调试脚本

**功能**：
- 测试登录流程
- 测试战斗页面功能
- 测试元素定位

**使用方法**：
```bash
python debug.py
```

**选项**：
1. 测试登录流程
2. 测试战斗页面（功能测试）
3. 测试战斗页面（元素定位）

### 2. Playwright Inspector

**功能**：
- 实时查看页面结构
- 测试元素定位器
- 单步执行操作
- 检查元素属性

**使用方法**：
```bash
PWDEBUG=1 python main.py
```

### 3. 日志系统

**功能**：
- 详细记录操作日志
- 记录错误信息
- 支持不同日志级别

**使用方法**：
```bash
# 实时查看
tail -f logs/game_bot.log

# 查看错误
grep ERROR logs/game_bot.log

# 查看调试信息
grep DEBUG logs/game_bot.log
```

### 4. 截图系统

**功能**：
- 自动保存关键节点截图
- 帮助分析问题
- 验证操作结果

**使用方法**：
```bash
# 查看所有截图
ls -lh screenshots/

# 查看最新截图
ls -lt screenshots/ | head -10
```

## 调试文档列表

### 1. DEBUG_STARTER.md - 调试入门指南

**适合人群**：初次调试

**内容**：
- 5分钟快速上手
- 分步骤调试流程
- 常见问题快速解决

### 2. DEBUG_GUIDE.md - 完整调试指南

**适合人群**：需要详细调试

**内容**：
- 调试前的准备
- 多种调试方法
- 常见问题调试
- 调试技巧
- 调试后的优化

### 3. DEBUG_QUICKREF.md - 调试快速参考

**适合人群**：快速查找解决方案

**内容**：
- 快速开始调试
- 调试工具使用
- 常用调试命令
- 定位器选择优先级
- 调试技巧

## 调试模式对比

| 模式 | 优点 | 缺点 | 适用场景 |
|------|------|------|----------|
| PWDEBUG=1 | 可视化，实时查看 | 需要手动操作 | 定位器调试 |
| debug.py | 自动化测试，详细输出 | 需要手动登录 | 功能测试 |
| LOG_LEVEL=DEBUG | 详细日志，无需干预 | 日志量大 | 问题排查 |

## 调试场景指南

### 场景1：测试新功能

**推荐工具**：debug.py

**步骤**：
1. `python debug.py`
2. 选择对应的功能测试
3. 观察日志输出
4. 检查截图结果

### 场景2：定位器调试

**推荐工具**：PWDEBUG=1

**步骤**：
1. `PWDEBUG=1 python main.py`
2. 在 Inspector 中测试定位器
3. 找到正确的定位器
4. 更新代码

### 场景3：问题排查

**推荐工具**：LOG_LEVEL=DEBUG + 日志查看

**步骤**：
1. 编辑 `config.py`：`LOG_LEVEL = "DEBUG"`
2. 运行脚本
3. 查看日志：`tail -f logs/game_bot.log`
4. 分析错误信息

### 场景4：性能优化

**推荐工具**：时间测量

**步骤**：
1. 记录开始时间
2. 执行操作
3. 记录结束时间
4. 计算耗时

## 调试最佳实践

### 1. 从小到大

- 先测试单个功能
- 再测试整个模块
- 最后测试完整流程

### 2. 保持记录

- 记录每次调试的问题
- 记录解决方法
- 记录优化建议

### 3. 使用版本控制

- 调试前提交代码
- 保留调试版本
- 便于回退

### 4. 分离关注点

- 定位器问题：使用 PWDEBUG=1
- 功能逻辑：使用 debug.py
- 性能问题：使用时间测量

## 调试配置示例

### 开发调试配置

```python
# config.py
HEADLESS = False
SLOW_MO = 500
LOG_LEVEL = "DEBUG"
TIMEOUT = 60000
SAVE_SCREENSHOTS = True
```

### 生产运行配置

```python
# config.py
HEADLESS = True
SLOW_MO = 100
LOG_LEVEL = "INFO"
TIMEOUT = 30000
SAVE_SCREENSHOTS = False
```

## 常见调试流程

### 流程1：快速定位问题

```bash
# 1. 清理环境
rm -rf logs/* screenshots/*

# 2. 启用详细日志
# 编辑 config.py: LOG_LEVEL = "DEBUG"

# 3. 运行脚本
python main.py

# 4. 查看日志
tail -f logs/game_bot.log

# 5. 分析问题
grep ERROR logs/game_bot.log
```

### 流程2：定位器调试

```bash
# 1. 启用 Inspector
PWDEBUG=1 python main.py

# 2. 在 Inspector 中测试定位器
# 3. 找到正确的定位器
# 4. 更新代码

# 5. 重新测试
python main.py
```

### 流程3：功能测试

```bash
# 1. 使用调试脚本
python debug.py

# 2. 选择要测试的功能
# 3. 观察输出结果
# 4. 检查截图

# 5. 分析问题
# 6. 修复问题
# 7. 重新测试
```

## 调试技巧总结

### 技巧1：截图对比

- 操作前截图
- 操作后截图
- 对比差异

### 技巧2：页面保存

- 保存页面HTML
- 在浏览器中查看
- 分析页面结构

### 技巧3：日志过滤

```bash
# 只看错误
grep ERROR logs/game_bot.log

# 只看特定模块
grep "战斗页面" logs/game_bot.log

# 只看关键信息
grep "成功\|失败\|错误" logs/game_bot.log
```

### 技巧4：时间测量

```python
import time

start = time.time()
# 执行操作
end = time.time()
logger.info(f"耗时: {end - start:.2f} 秒")
```

## 调试资源

### 文档
- `DEBUG_STARTER.md` - 入门指南
- `DEBUG_GUIDE.md` - 完整指南
- `DEBUG_QUICKREF.md` - 快速参考
- `USAGE_V3.md` - 使用指南

### 工具
- `debug.py` - 调试脚本
- `PWDEBUG=1` - Inspector
- `tail -f` - 日志查看

### 截图
- `screenshots/` - 自动截图
- `向僵尸开炮截图文件/` - 游戏截图

## 调试检查清单

### 调试前
- [ ] 清理日志和截图
- [ ] 配置正确的日志级别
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

## 总结

调试工具已准备就绪：
- ✅ 调试脚本 (debug.py)
- ✅ 调试文档 (3个）
- ✅ 日志系统
- ✅ 截图系统
- ✅ Playwright Inspector

选择合适的工具和文档，开始调试吧！

---

**祝调试顺利！**
