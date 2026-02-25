# 向僵尸开炮自动化脚本 - 项目总结

## 项目概述

本项目是一个基于 Python + Playwright 的网页游戏自动化脚本，专门为"向僵尸开炮"游戏开发，支持日常奖励领取和环球救援自动战斗功能。

## 主要特性

- 自动等待扫码登录后执行任务
- 模块化设计，易于扩展
- 完善的日志记录和截图功能
- 支持配置化参数调整
- 跨平台支持（Windows、Linux、Mac）

## 项目结构

```
workspace/
├── main.py                      # 主程序入口
├── config.py                    # 配置文件
├── logger.py                    # 日志模块
├── login_handler.py             # 登录处理
├── daily_rewards_handler.py     # 日常奖励处理
├── global_rescue_handler.py     # 环球救援处理
├── selectors.py                 # 元素定位器配置
├── test.py                      # 测试脚本
├── requirements.txt             # 依赖包列表
├── run.sh                       # Linux/Mac 启动脚本
├── run.bat                      # Windows 启动脚本
├── README.md                    # 项目说明
├── USAGE.md                     # 详细使用文档
├── FILES.md                     # 文件说明
└── .env.example                 # 环境变量示例
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. 运行脚本

**Linux/Mac:**
```bash
bash run.sh
```

**Windows:**
```bash
run.bat
```

**或直接运行:**
```bash
python main.py
```

## 重要提示

### 需要配置的元素定位器

由于无法直接访问游戏页面，以下模块中的元素定位器需要您根据实际页面进行配置：

1. **login_handler.py** - 登录相关的元素定位
2. **daily_rewards_handler.py** - 日常奖励按钮和领取按钮的定位
3. **global_rescue_handler.py** - 环球救援入口和战斗按钮的定位

### 如何配置

1. 运行 `test.py` 测试脚本
2. 使用浏览器开发者工具（F12）查看元素
3. 更新 `selectors.py` 中的定位器
4. 取消注释各模块中的相关代码

## 功能说明

### 1. 登录流程

- 打开游戏登录页面
- 等待二维码显示
- **提示用户扫码登录**
- 检测登录成功后自动继续

### 2. 日常奖励

- 查找并点击日常奖励入口
- 收集所有可领取的奖励
- 关闭奖励面板

### 3. 环球救援

- 查找并进入环球救援
- 开始自动战斗
- 释放技能、自动攻击
- 退出战斗

## 调试技巧

### 查看日志

所有操作日志会保存到 `logs/game_bot.log`

### 查看截图

关键操作截图会保存到 `screenshots/` 目录

### 使用调试模式

```bash
PWDEBUG=1 python main.py
```

这会打开 Playwright Inspector，帮助您：
- 查看页面结构
- 测试元素定位器
- 单步执行操作

## 配置选项

在 `config.py` 中可以调整：

- `GAME_URL`: 游戏登录链接
- `HEADLESS`: 是否无头模式（显示/隐藏浏览器）
- `SLOW_MO`: 操作延迟（毫秒）
- `ENABLE_DAILY_REWARDS`: 是否启用日常奖励
- `ENABLE_GLOBAL_RESCUE`: 是否启用环球救援

## 常见问题

### Q: 脚本找不到元素怎么办？

A:
1. 使用测试脚本验证页面加载
2. 检查元素定位器是否正确
3. 增加等待时间
4. 查看截图确认元素是否存在

### Q: 如何处理弹窗？

A: 在操作前添加弹窗检测和关闭逻辑

### Q: 脚本运行后马上关闭？

A:
1. 设置 `HEADLESS=False` 查看错误
2. 检查日志文件
3. 确认依赖已正确安装

## 注意事项

1. **首次运行需要手动扫码登录**
2. **元素定位器需要根据实际页面配置**
3. **游戏更新可能需要重新配置定位器**
4. **请合理使用，避免频繁自动化操作**
5. **本脚本仅供学习交流使用，使用风险自负**

## 扩展功能

### 添加新任务

1. 创建新的处理器类
2. 在 `main.py` 中调用
3. 在 `config.py` 中添加开关

### 定时执行

使用系统定时任务（crontab 或任务计划程序）

### 多账号支持

通过配置文件管理多个账号

## 技术栈

- **Python 3.8+**
- **Playwright** - 浏览器自动化
- **Logging** - 日志记录

## 免责声明

本脚本仅供学习交流使用，使用本脚本可能违反游戏服务条款，请自行承担风险。

## 联系方式

如有问题或建议，请通过以下方式：
- 查看 `USAGE.md` 详细文档
- 检查 `logs/game_bot.log` 日志
- 使用测试脚本 `test.py` 调试

---

祝您使用愉快！
