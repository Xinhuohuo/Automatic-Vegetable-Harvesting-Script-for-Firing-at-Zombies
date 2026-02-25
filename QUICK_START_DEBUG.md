# 快速开始调试 - 3步上手

## 第1步：运行代码检查（30秒）

```bash
cd /workspace
python3 final_test.py
```

**预期结果**：
```
🎉 所有测试通过！项目已准备就绪！
```

## 第2步：选择调试方式

### 方式A：使用 Playwright Inspector（推荐）

```bash
# 启用调试模式
PWDEBUG=1 python3 main.py
```

**特点**：
- 可视化查看页面
- 实时测试定位器
- 单步执行操作

### 方式B：使用调试脚本

```bash
# 运行调试脚本
python3 debug.py
```

**选项**：
1. 测试登录流程
2. 测试战斗页面功能
3. 测试元素定位

### 方式C：使用主脚本

```bash
# 直接运行
python3 main.py
```

## 第3步：执行测试

### 如果选择方式A（Inspector）

1. 脚本会自动打开 Inspector
2. 在 Inspector 中查看页面结构
3. 测试定位器是否正确
4. 查看日志输出

### 如果选择方式B（调试脚本）

1. 选择要测试的功能
2. 扫码登录
3. 观察执行过程
4. 查看日志和截图

### 如果选择方式C（主脚本）

1. 选择要执行的模块
2. 输入：`1 2 3` 或 `all`
3. 扫码登录
4. 自动执行任务

## 查看结果

### 查看日志

```bash
# 实时查看
tail -f logs/game_bot.log

# 查看错误
grep ERROR logs/game_bot.log
```

### 查看截图

```bash
# 列出所有截图
ls -lh screenshots/

# 查看最新截图
ls -lt screenshots/ | head -10
```

## 快速参考

| 需求 | 命令 |
|------|------|
| 代码检查 | `python3 final_test.py` |
| Inspector调试 | `PWDEBUG=1 python3 main.py` |
| 调试脚本 | `python3 debug.py` |
| 主脚本 | `python3 main.py` |
| 查看日志 | `cat logs/game_bot.log` |
| 查看截图 | `ls screenshots/` |

## 常见问题

### Q: 测试失败？

A: 运行 `python3 final_test.py` 查看详细信息

### Q: 无法导入模块？

A: 运行 `python3 diagnose.py` 诊断问题

### Q: 想可视化调试？

A: 运行 `PWDEBUG=1 python3 main.py`

### Q: 想测试单个功能？

A: 运行 `python3 debug.py` 选择功能测试

## 调试文档

- `DEBUG_READY_REPORT.md` - 调试准备就绪报告
- `DEBUG_STARTER.md` - 调试入门指南
- `DEBUG_QUICKREF.md` - 调试快速参考
- `DEBUG_GUIDE.md` - 完整调试指南

## 下一步

1. ✅ 运行代码检查：`python3 final_test.py`
2. ✅ 选择调试方式
3. ✅ 执行测试
4. ✅ 查看结果
5. ✅ 根据结果优化代码

---

**3步开始调试！** 🚀
