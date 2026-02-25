# 快速开始指南 - 向僵尸开炮自动化脚本

## 立即开始（3步）

### 1. 安装依赖

```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. 运行脚本

```bash
python main.py
```

### 3. 扫码登录

脚本会自动：
- 打开浏览器
- 显示二维码
- 等待您扫码
- 自动执行任务

## 默认执行的任务

当前默认启用：

1. **寰球救援** - 自动战斗（10轮）
2. **元素试炼** - 领取挂机奖励 + 核心试炼挑战

## 配置任务

编辑 `config.py` 文件：

```python
# 启用/禁用任务
ENABLE_GLOBAL_RESCUE = True      # 寰球救援
ENABLE_ELEMENT_TRIAL = True      # 元素试炼
ENABLE_ABYSS_CHALLENGE = False   # 深渊挑战
ENABLE_TERMINAL_CRISIS = False  # 终末危机
ENABLE_EXPEDITION = False       # 远征
ENABLE_LEGION = False           # 军团

# 调整参数
GLOBAL_RESCUE_CONFIG = {
    "max_rounds": 10,      # 战斗轮次
    "auto_battle": True,   # 自动战斗
    "use_speed_up": True,  # 加速
}

ELEMENT_TRIAL_CONFIG = {
    "collect_idle_rewards": True,  # 领取挂机奖励
    "core_trial": {
        "enabled": True,
        "auto_challenge": True,
        "max_challenges": 5,
    },
}
```

## 查看结果

### 日志

```bash
cat logs/game_bot.log
```

### 截图

```bash
ls screenshots/
```

## 常用命令

```bash
# 运行脚本
python main.py

# 调试模式
PWDEBUG=1 python main.py

# 测试脚本
python test.py

# Linux/Mac 快速启动
bash run.sh

# Windows 快速启动
run.bat
```

## 调试

如果遇到问题：

1. **查看日志**：`cat logs/game_bot.log`
2. **查看截图**：检查 `screenshots/` 目录
3. **使用调试模式**：`PWDEBUG=1 python main.py`
4. **调整延迟**：修改 `config.py` 中的 `SLOW_MO`

## 重要提示

- 首次运行需要手动扫码登录
- 脚本会等待登录完成后自动执行
- 如有问题，查看日志和截图
- 建议先在测试环境验证

## 详细文档

- `UPDATE_NOTES.md` - 详细更新说明和配置教程
- `USAGE.md` - 完整使用文档
- `QUICKREF.md` - 快速参考指南

---

**祝您使用愉快！**
