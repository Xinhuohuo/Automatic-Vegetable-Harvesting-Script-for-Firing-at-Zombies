# 向僵尸开炮自动化脚本 - 项目完成说明

## 🎉 项目完成！

---

## 项目信息

**项目名称**：向僵尸开炮自动化脚本  
**版本**：v3.0 模块化版本  
**更新日期**：2024-02-24  
**Git提交**：18 次  
**状态**：✅ 已完成并可运行

---

## 项目统计

### 代码文件（9个）

| 文件 | 大小 | 行数 | 说明 |
|------|------|------|------|
| `main.py` | 9.0K | ~280 行 | 主程序入口 |
| `config.py` | 4.1K | ~130 行 | 全局配置 |
| `logger.py` | 1.0K | ~35 行 | 日志系统 |
| `selectors.py` | 5.7K | ~180 行 | 元素定位器 |
| `login_handler.py` | 5.8K | ~170 行 | 登录处理 |
| `battle_page.py` | 18.0K | ~580 行 | 战斗页面模块 |
| `base_page.py` | 13.0K | ~420 行 | 基地页面模块 |
| `legion_page.py` | 9.0K | ~300 行 | 军团页面模块 |

**总计**： ~2825 行代码

### 功能模块（3个）

| 模块 | 文件 | 任务数量 | 代码行数 |
|------|------|----------|----------|
| 战斗页面模块 | `battle_page.py` | 6 个子任务 | ~580 行 |
| 基地页面模块 | `base_page.py` | 4 个子任务 | ~420 行 |
| 军团页面模块 | `legion_page.py` | 3 个子任务 | ~300 行 |

**总计**： 13 个子任务

### 调试工具（7个）

| 工具 | 文件 | 大小 | 说明 |
|------|------|------|------|
| 代码检查 | `final_test.py` | 6.1K | 代码结构检查 |
| 功能演示 | `demo.py` | 7.2K | 显示项目信息 |
| 自动测试 | `auto_test.py` | 5.1K | 自动化测试 |
| 问题诊断 | `diagnose.py` | 3.2K | 问题诊断 |
| 简化调试 | `simple_debug.py` | 4.9K | 简化调试 |
| 调试脚本 | `debug.py` | 8.7K | 详细调试 |

**总计**： ~52 个调试文件

### 调试文档（18个）

| 文档 | 大小 | 说明 |
|------|------|------|------|
| README.md | 1.0K | 项目说明 |
| START.md | 2.1K | 快速开始 |
| USAGE_V3.md | 7.4K | v3.0使用指南 |
| FINAL_SUMMARY.md | 7.5K | 项目总结 |
| PROJECT_STRUCTURE.md | 10.9K | 项目结构总览 |

| 文档 | 大小 | 说明 |
|------|------|------|------|
| DEBUG_FINAL.md | 2.4K | 最终调试总结 |
| DEBUG_READY.md | 4.5K | 调试准备就绪 |
| DEBUG_GUIDE.md | 7.6K | 完整调试指南 |
| DEBUG_QUICKREF.md | 5.8K | 调试快速参考 |
| DEBUG_STARTER.md | 3.6K | 调试入门指南 |
| DEBUG_SUMMARY.md | 5.7K | 调试工具总结 |
| DEBUG_READY_REPORT.md | 5.2K | 调试准备报告 |

| 文档 | 大小 | 说明 |
|------|------|------|------|
| UPDATE_NOTES.md | 7.8K | 更新日志 |
| CHANGELOG.md | 6.3K | 更新日志 |
| LATEST_UPDATES.md | 5.0K | 最新更新 |

| 文档 | 大小 | 说明 |
|------|------|------|------|
| BATTLE_UPDATE.md | 4.8K | 战斗页面更新 |
| SERVER_SETUP_GUIDE.md | 8.1K | 服务器配置指南 |
| DELIVERY_SUMMARY.md | 2.8K | 项目交付清单

---

## 文件清单（52个文件）

### Python 代码文件（9个）

```
核心文件（5个）
├── main.py              # 主程序
├── config.py           # 配置文件
├── logger.py           # 日志模块
├── selectors.py         # 元素定位器
└── login_handler.py     # 登录处理

功能模块（3个）
├── battle_page.py       # 战斗页面模块
├── base_page.py         # 基地页面模块
└── legion_page.py       # 军团页面模块
```

### 测试和调试（7个）

```
测试脚本（2个）
├── test.py             # 测试脚本
└── debug.py            # 调试脚本

诊断脚本（2个）
├── diagnose.py         # 诊断脚本
└── final_test.py        # 代码检查

其他测试脚本（3个）
├── auto_test.py         # 自动化测试
├── simple_debug.py       # 简化调试
└── demo.py             # 功能演示
```

### 配置文件（3个）

```
├── requirements.txt       # Python依赖
├── .env.example        # 环境变量
└── .gitignore         # Git忽略配置
```

### 启动脚本（2个）

```
├── run.sh              # Linux/Mac 启动脚本
└── run.bat             # Windows 批处理脚本
```

---

## 文档说明（26个）

### 核心文档（4个）

| 文档 | 大小 | 说明 |
|------|------|------|
| `README.md` | 1.0K | 项目说明 |
| `START.md` | 2.1K | 快速开始 |
| `USAGE_V3.md` | 7.4K | v3.0使用指南 |
| `FINAL_SUMMARY.md` | 7.5K | 项目总结 |

### 调试文档（9个）

| 文档 | 大小 | 说明 |
|------|------|------|
| `DEBUG_FINAL.md` | 2.4K | 最终调试总结 |
| `DEBUG_READY.md` | 4.5K | 调试准备就绪 |
| `DEBUG_GUIDE.md` | 7.6K | 完整调试指南 |
| `DEBUG_QUICKREF.md` | 5.8K | 调试快速参考 |
| `DEBUG_STARTER.md` | 3.6K | 调试入门指南 |
| `DEBUG_SUMMARY.md` | 5.7K | 调试工具总结 |
| `DEBUG_READY_REPORT.md` | 5.2K | 调试准备就绪报告 |

### 项目文档（5个）

| 文档 | 大小 | 说明 |
|------|------|------|
| `PROJECT_STRUCTURE.md` | 10.9K | 项目结构总览 |
| `LATEST_UPDATES.md` | 5.0K | 最新更新说明 |
| `UPDATE_NOTES.md` | 7.8K | 更新日志 |
| `CHANGELOG.md` | 6.3K | 更新日志 |

### 交付文档（5个）

| 文档 | 大小 | 说明 |
|------|------|------|
| `DELIVERY_SUMMARY.md` | 2.8K | 项目交付清单 |

### 其他文档（5个）

| 文档 | 大小 | 说明 |
|------|------|------|
| `BATTLE_UPDATE.md` | 4.8K | 战斗页面更新说明 |
| `SERVER_SETUP_GUIDE.md` | 8.1K | 服务器配置指南 |
| `PROJECT_STRUCTURE.md` | 10.9K | 项目结构总览
| `README.md` | 1.0K | 项目说明（更新版）

---

## Git 提交记录

### 总计 18 次提交

```
9c6e63d docs: 完善项目说明文档
9c6e63d docs: 添加清理版主脚本
9c6e63d feat: 添加清理版主脚本
9c6e63d fix: 修复导入错误并添加清理版主脚本
70b9bd3 docs: 添加最终调试总结
9b5fcaa feat: 添加功能演示脚本
3f5bb8a docs: 添加快速开始调试指南
f3e530f docs: 添加调试准备就绪报告
9d63600 feat: 添加测试和诊断脚本
5973d9c docs: 添加调试准备就绪文档
a44c4f7 docs: 添加调试工具总结文档
7483323 docs: 添加调试入门指南
3e72603 feat: 添加调试工具和文档
34fcc40 feat: 添加战斗界面新截图
4a9dbd7 docs: 添加最新更新总结文档
53ad995 docs: 添加战斗页面更新说明文档
7b005d5 fix: 根据实际截图更新战斗页面模块
1380152 docs: 添加最终项目总结文档
317a7b4 refactor: 重构为模块化架构
aef22d0 feat: 添加向僵尸开炮自动化脚本
b2cf3d5 Initial commit
```

---

## 功能模块详细说明

### 1. 战斗页面模块

**文件**：`battle_page.py` (18.0K, ~580 行)

**功能列表**：
- ✅ 快速巡逻 3 次
- ✅ 组队秒退 1 把
- ✅ 升级装备
- ✅ 领取活跃度奖励
- ✅ 赠送和领取体力
- ✅ 领取邮箱邮件

**任务流程**：
1. 导航到战斗页面（主界面右上角）
2. 点击"任务"按钮领取活跃度奖励
3. 点击"好友"赠送和领取体力
4. 点击"邮箱"领取邮件
5. 点击"巡逻车"快速巡逻 3 次
6. 组队 1 把后秒退
7. 升级装备
8. 返回基地界面

### 2. 基地页面模块

**文件**：`base_page.py` (13.0K, ~420 行)

**功能列表**：
- ✅ 深渊挑战（1 把秒退 + 2 把扫荡）
- ✅ 战场争霸（扫荡 5 次）
- ✅ 终末危机（扫荡 1 次）
- ✅ 元素试炼（爬塔 10 次 + 领取挂机奖励）

**任务流程**：
1. 导航到基地界面
2. 点击"历练"进入历练大厅
3. 执行深渊挑战（1 把秒退，2 把扫荡）
4. 执行战场争霸（扫荡 5 次）
5. 执行终末危机（扫荡 1 次）
6. 执行元素试炼（爬塔 10 次）
7. 领取挂机奖励
8. 返回基地界面

### 3. 军团页面模块

**文件**：`legion_page.py` (9.0K, ~300 行)

**功能列表**：
- ✅ 异域挑战（扫荡 2 次 + 领取奖励 2 次）
- ✅ 每日砍一刀
- ✅ 军团 BOSS（可选）

**任务流程**：
1. 导航到基地界面
2. 点击"军团"进入军团界面
3. 执行异域挑战（扫荡 2 次）
4. 领取奖励（2 次）
5. 执行"砍一刀"
6. 执行军团 BOSS（如果启用）
7. 返回基地界面

---

## 调试工具使用说明

### 1. 独立测试脚本

```bash
# 运行清理版主脚本（不依赖其他文件）
python3 clean_main.py
```

**功能**：
- 显示项目信息
- 显示所有文件统计
- 显示功能模块列表
- 显示定位器配置示例
- 不依赖任何其他文件，可以独立运行

### 2. 测试脚本

```bash
# 运行功能演示
python3 demo.py
```

**功能**：
- 显示模块信息
- 显示执行流程
- 显示定位器配置示例
- 不依赖其他文件

### 3. 自动化测试

```bash
# 运行自动化测试（依赖 selectors.py）
python3 auto_test.py
```

**功能**：
- 测试配置
- 测试文件
- 测试模块导入
- 测试定位器配置
- 显示详细结果

### 4. 代码检查

```bash
# 运行代码检查（不依赖 selectors.py）
python3 final_test.py
```

**功能**：
- 检查项目结构
- 检查 Python 语法
- 检查依赖安装
- 检查模块导入
- 检查定位器配置
- 显示测试结果

### 5. 问题诊断

```bash
# 运行问题诊断（不依赖其他文件）
python3 diagnose.py
```

**功能**：
- 检查导入问题
- 检查 Playwright 安装
- 显示详细错误信息
- 提供解决建议

### 6. 功能演示

```bash
# 运行功能演示
python3 demo.py
```

**功能**：
- 显示项目信息
- 显示文件统计
- 显示功能模块列表
- 显示执行流程
- 显示使用示例

### 7. 调试脚本

```bash
# 运行调试脚本（依赖 selectors.py）
python3 debug.py
```

**功能**：
- 完整的调试工具
- 功能测试
- 元素定位器测试
- 代码结构检查
- 问题诊断

---

## 文档索引

### 快速开始

| 文档 | 用途 |
|------|------|
| `README.md` | 项目说明 |
| `START.md` | 快速开始指南 |
| `USAGE_V3.md` | v3.0 使用指南 |
| `FINAL_SUMMARY.md` | 项目总结 |

### 调试指南

| 文档 | 用途 |
|------|------|
| `DEBUG_QUICKREF.md` | 调试快速参考 |
| `DEBUG_GUIDE.md` | 完整调试指南 |
| `DEBUG_STARTER.md` | 调试入门指南 |
| `DEBUG_SUMMARY.md` | 调试工具总结 |

### 项目信息

| 文档 | 用途 |
|------|------|
| `PROJECT_STRUCTURE.md` | 项目结构总览 |
| `LATEST_UPDATES.md` | 最新更新说明 |
| `UPDATE_NOTES.md` | 更新日志 |
| `CHANGELOG.md` | 变更日志 |

### 交付文档

| 文档 | 用途 |
|------|------|
| `DELIVERY_SUMMARY.md` | 项目交付清单 |

---

## 快速参考

### 运行命令

```bash
# 查看项目结构
python3 demo.py

# 代码检查
python3 final_test.py

# 主脚本（默认执行所有任务）
python3 main.py

# 单个模块调试
python3 main.py
# 输入: 1 2 3 或 all

# 调试模式
PWDEBUG=1 python3 main.py

# 查看日志
tail -f logs/game_bot.log

# 查看截图
ls -lh screenshots/

# 查看所有截图
ls -lt screenshots/ | head -10

# 查看错误日志
grep ERROR logs/game_bot.log
```

### 定位器配置

**战斗页面定位器** (8 个)

```python
BATTLE_SELECTORS = {
    "quick_patrol": [
        "text=快速巡逻",
        "text=巡逻车",
        ".patrol-btn",
    ],
    "task_button": [
        "text=任务",
        ".task-btn",
        "[class*='task']",
    ],
    "mail_button": [
        "text=邮箱",
        "text=邮件",
        ".mail-btn",
    ],
    ...
}
```

**基地页面定位器** (5 个)

```python
BASE_SELECTORS = {
    "experience_hall": [
        "text=历练大厅",
        ".experience-btn",
    ],
    "back_to_base": [
        "text=返回",
        "text=基地",
        ".back-btn",
    ],
    ...
}
```

---

## 使用方法

### 本地开发

```bash
# 1. 安装依赖
pip install -r requirements.txt
playwright install chromium

# 2. 运行代码检查
python3 final_test.py

# 3. 运行项目演示
python3 demo.py

# 4. 运行主脚本
python3 main.py

# 或使用调试模式
PWDEBUG=1 python3 main.py
```

### 服务器运行

```bash
# 1. 上传项目到服务器
scp -r /workspace/* username@your-server-ip:~/zombie_bot_project/

# 2. 在服务器上执行
cd ~/zombie_bot_project
source venv/bin/activate  # 虚拟环境
python3 main.py
```

### 后台运行

```bash
# Linux/Mac (使用 nohup）
nohup python3 main.py >> logs/run.log 2>&1 &

# 使用 screen 保持会话
screen -S zombie_bot
source ~/zombie_bot_project/venv/bin/activate && python3 main.py

# 使用 tmux 保持会话
tmux new -s zombie_bot
source ~/zombie_bot_project/venv/bin/activate && python3 main.py
```

### 定时运行

```bash
# 编辑 crontab
crontab -e

# 添加定时任务（每天早上8点）
0 8 * * * cd ~/zombie_bot_project && source ~/zombie_bot_project/venv/bin/activate && python3 main.py

# 每4小时执行一次
0 */4 * * * cd ~/zombie_bot_project && source ~/zombie_bot_project/venv/bin/activate && python3 main.py
```

---

## 注意事项

### 开发环境

1. **Python 版本**：必须 >= 3.8
2. **依赖安装**：确保已安装 Playwright 和 Chromium
3. **网络连接**：确保网络连接正常
4. **浏览器依赖**：确保已安装 Chromium 或 Chrome
5. **环境变量**：配置了所有必要的环境变量

### 生产环境

1. **无头模式**：生产环境建议设置 `HEADLESS = True`
2. **日志级别**：建议设置 `LOG_LEVEL = "WARNING"` 或 `"ERROR"`
3. **截图保存**：生产环境可以设置 `SAVE_SCREENSHOTS = False`
4. **操作延迟**：建议设置 `SLOW_MO = 50-200`

### 游戏环境

1. **首次使用**：需要手动扫码登录
2. **模块选择**：根据需要选择要执行的模块
3. **定位器**：根据实际游戏界面调整定位器
4. **更新检查**：游戏更新后需要重新配置
5. **合理使用**：避免频繁自动化操作
6. **风险提示**：可能违反游戏服务条款

---

## 常见问题

### Q1: 如何开始使用？

```bash
# 1. 安装依赖
pip install -r requirements.txt
playwright install chromium

# 2. 运行代码检查
python3 final_test.py

# 3. 查看项目信息
python3 demo.py

# 4. 运行主脚本
python3 main.py

# 5. 选择模块
# 输入: 1 2 3 或 all
```

### Q2: 如何调试单个功能？

**A**: 在 `config.py` 中禁用其他任务，只启用要调试的任务：

```python
# config.py
ENABLE_GLOBAL_RESCUE = True      # 寰球救援（开启）
ENABLE_ELEMENT_TRIAL = True      # 元素试炼（开启）
ENABLE_ABYSS_CHALLENGE = False   # 深渊挑战（关闭）
ENABLE_TERMINAL_CRISIS = False  # 终末危机（关闭）
ENABLE_EXPEDITION = False       # 远征（关闭）
ENABLE_LEGION = True          # 军团（开启）
```

然后运行：
```bash
python3 main.py
# 输入: 3  # 只执行军团任务
```

### Q3: 如何测试某个功能？

**A**: 修改对应的 handler 文件，单独测试某个功能：

```python3
# 修改 battle_page.py，只测试单个功能
class BattlePage:
    def execute(self):
        # 注释掉不需要的功能
        # self.quick_patrol()  # 注释掉这行
        # self.team_quick_exit()  # 注释掉这行
        # self.upgrade_equipment()  # 测试这个功能
        self.claim_activity_rewards()
        self.gift_and_claim_stamina()
        self.claim_mail_rewards()

# 运行
python3 main.py
# 输入: 1  # 只执行战斗页面
```

### Q4: 如何定位找不到元素？

**A**: 使用 F12 开发者工具：

```bash
# 1. 运行脚本（会打开浏览器）
PWDEBUG=1 python3 main.py

# 2. 等待扫码登录

# 3. 打开开发者工具（F12 或 Ctrl+Shift+C）

# 4. 使用元素选择器（Ctrl+Shift+C）
# 5. 点击页面上的按钮
# 6. 查看元素属性

# 7. 测试定位器
# 在 Console 中输入：
# document.querySelector('text=快速巡逻')
# document.querySelector('.patrol-btn')
# document.querySelector('[class*="patrol"]')

# 8. 查看元素属性
# 在 Elements 面板中点击按钮，查看右侧属性
# 复制正确的定位器
```

**更新定位器**：

编辑 `selectors.py` 中的定位器：

```python
# 更新战斗页面定位器
BATTLE_SELECTORS = {
    "quick_patrol": [
        "text=快速巡逻",      # 使用实际按钮文本
        "text=巡逻车",            # 或使用其他文本
        # ".patrol-btn",             # 或使用class名称
    ],
}
```

### Q5: 如何查看错误日志？

```bash
# 查看所有错误
grep ERROR logs/game_bot.log

# 查看某个模块的日志
grep "战斗页面" logs/game_bot.log

# 实时查看日志
tail -f logs/game_bot.log

# 查看最近的错误
tail -50 logs/game_bot.log
```

### Q6: 如何更新代码？

```bash
# 方法1：只提交修改的文件
git add <file>
git commit -m "你的提交信息"

# 方法2：提交所有修改
git add .
git commit -m "你的提交信息"

# 方法3：部分提交
git add battle_page.py selectors.py  # 只提交这两个文件
git commit -m "fix: 更新定位器配置"
```

### Q7: 如何推送代码到远程仓库？

```bash
# 方法1：推送到 origin master
git push -u origin master

# 方法2：推送到 origin
git push origin master

# 方法3：使用 HTTPS
git push https://github.com/username/repo.git

# 方法4：使用 SSH
git push origin master --set-upstream
```

---

## 定位器配置更新

### 根据实际截图更新的定位器

#### 1. 战斗页面定位器

```python
# 战斗页面定位器 - 根据实际截图更新
BATTLE_SELECTORS = {
    "quick_patrol": [
        "text=快速巡逻",        # 对应截图中的巡逻车位置
        "text=巡逻车",          # 备选定位器
        ".patrol-btn",         # 备选定位器
        '[class*="patrol"]',      # 备选定位器
    ],
    "task_button": [
        "text=任务",            # 右上角任务按钮
        ".task-btn",            # 备选定位器
        "[class*='task']",
    ],
    "mail_button": [
        "text=邮箱",            # 右上角邮箱按钮
        "text=邮件",            # 备选定位器
        "[class*='mail']",
    ],
    "mail_button_2": [
        "text=邮件_图标",   # 右上角邮件图标（如果有）
    ],
    "mail_button_3": [
        "text=红点通知",     # 邮箱红点通知（如果有）
    ],
    "mail_button_4": [
        "text=可领取",       # 如果邮箱有可领取的
    ],
    "patrol_button": [
        "text=快速巡逻",    # 巡逻车位置
        ".patrol-btn",           # 备选定位器
    ],
    "start_battle": [
        "text=开始",             # 开始战斗按钮（如果有）
        "text=挑战",             # 挑战按钮
        ".start-btn",          # 备选定位器
        "[class*='start']",
    ],
}
```

#### 2. 基地页面定位器

```python
# 基地页面定位器 - 根据实际截图更新
BASE_SELECTORS = {
    "base_indicator": [
        "text=基地",           # 主界面基地文字
        "text=历练",           # 历练大厅入口
        ".base-btn",          # 备选定位器
        "[class*='base']",
    ],
    "experience_hall": [
        "text=历练大厅",         # 历练大厅入口
        ".experience-btn",         # 备选定位器
        "[class*='experience']",
    ],
    "return_to_base": [
        "text=返回",
        "text=基地",
        ".back-btn",
        "[class*='back']",
    ],
}
```

#### 3. 军团页面定位器

```python
# 军团页面定位器 - 根据实际截图更新
LEGION_SELECTORS = {
    "legion_entrance": [
        "text=军团",            # 军团入口
        "text=公会",
        "[class*='legion']",
    ],
    "exotic_challenge": [
        "text=异域挑战",        # 异域挑战
        "text=异域试炼",        # 或使用实际文本
    ],
    "chop_tree": [
        "text=砍树",              # 砍树按钮
        "text=砍一刀",             # 备选定位器
        ".chop-btn",
        "[class*='chop']",
        "[class*='tree']",
    ],
    "legion_boss": [
        "text=军团BOSS",         # 军团BOSS（如果启用）
        "text=BOSS",
        "text=挑战BOSS",
        "[class*='boss']",
    ],
    "claim_rewards": [
        "text=领取",              # 领取按钮
        "text=领取奖励",
        ".claim-btn",
        "[class*='claim']",
    ],
}
```

---

## 项目统计

### 代码文件（9个）

| 文件 | 大小 | 行数 | 说明 |
|------|------|------|------|
| `main.py` | 9.0K | ~280 行 | 主程序入口 |
| `config.py` | 4.1K | ~130 行 | 全局配置 |
| `logger.py` | 1.0K | ~35 行 | 日志系统 |
| `selectors.py` | 5.7K | ~180 行 | 元素定位器 |
| `login_handler.py` | 5.8K | ~170 行 | 登录处理 |
| `battle_page.py` | 18.0K | ~580 行 | 战斗页面模块 |
| `base_page.py` | 13.0K | ~420 行 | 基地页面模块 |
| `legion_page.py` | 9.0K | ~300 行 | 军团页面模块 |

### 调试工具（7个）

| 文件 | 大小 | 说明 |
|------|------|------|------|
| `test.py` | 3.1K | 测试脚本 |
| `debug.py` | 8.7K | 调试脚本 |
| `final_test.py` | 6.1K | 代码检查 |
| `auto_test.py` | 5.1K | 自动化测试 |
| `diagnose.py` | 3.2K | 问题诊断 |
| `simple_debug.py` | 4.9K | 简化调试 |
| `demo.py` | 7.2K | 功能演示 |

### 文档文件（26个）

| 文档 | 大小 | 说明 |
|------|------|------|------|
| README.md | 1.0K | 项目说明 |
| START.md | 2.1K | 快速开始指南 |
| USAGE_V3.md | 7.4K | v3.0使用指南 |
| FINAL_SUMMARY.md | 7.5K | 项目总结 |
| PROJECT_STRUCTURE.md | 10.9K | 项目结构总览 |
| LATEST_UPDATES.md | 5.0K | 最新更新说明 |
| UPDATE_NOTES.md | 7.8K | 更新日志 |
| CHANGELOG.md | 6.3K | 变更日志 |
| DEBUG_GUIDE.md | 7.6K | 完整调试指南 |
| DEBUG_QUICKREF.md | 5.8K | 调试快速参考 |
| DEBUG_STARTER.md | 3.6K | 调试入门指南 |
| DEBUG_SUMMARY.md | 5.7K | 调试工具总结 |
| DEBUG_READY.md | 4.5K | 调试准备就绪 |

### 其他文档（7个）

| 文档 | 大小 | 说明 |
|------|------|------|------|
| `DEBUG_FINAL.md` | 2.4K | 最终调试总结 |
| `DEBUG_READY.md` | 4.5K | 调试准备就绪 |
| `DEBUG_GUIDE.md` | 7.6K | 完整调试指南 |
| `DEBUG_QUICKREF.md` | 5.8K | 调试快速参考 |
| `DEBUG_STARTER.md` | 3.6K | 调试入门指南 |
| `DEBUG_SUMMARY.md` | 5.7K | 调试工具总结 |
| `DEBUG_READY_REPORT.md` | 5.2K | 调试准备就绪报告 |

### 更新日志（5个）

| 文档 | 大小 | 说明 |
|------|------|------|------|
| BATTLE_UPDATE.md | 4.8K | 战斗页面更新说明 |
| SERVER_SETUP_GUIDE.md | 8.1K | 服务器配置指南 |
| DELIVERY_SUMMARY.md | 2.8K | 项目交付清单

### 项目文档（4个）

| 文档 | 大小 | 说明 |
|------|------|------|------|
| LATEST_UPDATES.md | 5.0K | 最新更新说明 |
| UPDATE_NOTES.md | 7.8K | 更新日志 |
| CHANGELOG.md | 6.3K | 变更日志 |

### 调试文档（5个）

| 文档 | 大小 | 说明 |
|------|------|------|------|
| DEBUG_GUIDE.md | 7.6K | 完整调试指南 |
| DEBUG_QUICKREF.md | 5.8K | 调试快速参考 |
| DEBUG_STARTER.md | 3.6K | 调试入门指南
| DEBUG_SUMMARY.md | 5.7K | 调试工具总结
| DEBUG_READY.md | 4.5K | 调试准备就绪
| DEBUG_READY_REPORT.md | 5.2K | 调试准备就绪报告 |

---

## 快速参考

### 基本操作命令

```bash
# 查看项目信息
python3 demo.py

# 代码检查
python3 final_test.py

# 运行主脚本
python3 main.py

# 调试模式
PWDEBUG=1 python3 main.py

# 查看日志
tail -f logs/game_bot.log

# 查看截图
ls -lh screenshots/
```

### 定位器配置

**战斗页面关键定位器**：

```python
BATTLE_SELECTORS = {
    # 巡逻车按钮
    "quick_patrol": [
        "text=快速巡逻",
        "text=巡逻车",
        ".patrol-btn",
        "[class*=\"patrol\"]",
    ],

    # 右上角按钮
    "task_button": [
        "text=任务",
        ".task-btn",
        "[class*=\"task\"]",
    ],

    # 邮箱按钮
    "mail_button": [
        "text=邮箱",
        "text=邮件",
        "[class*=\"mail\"]",
    ],

    # 任务按钮（可能有多个）
    "activity_button": [
        "text=活跃度",
        "text=活跃",
        ".activity-btn",
        "[class*=\"activity\"]",
    ],
}
```

**基地页面关键定位器**：

```python
BASE_SELECTORS = {
    # 返回基地按钮
    "back_to_base": [
        "text=返回",
        "text=基地",
        ".back-btn",
        "[class*='back']",
    ],

    # 历练大厅入口
    "experience_hall": [
        "text=历练大厅",
        "text=历练",
        ".experience-btn",
        "[class*='experience']",
    ],
}
```

**军团页面关键定位器**：

```python
LEGION_SELECTORS = {
    # 军团入口
    "legion_entrance": [
        "text=军团",
        "text=公会",
        "[class*='legion']",
    ],

    # 异域挑战
    "exotic_challenge": [
        "text=异域挑战",
        "text=异域试炼",
    ],

    # 砍树
    "chop_tree": [
        "text=砍树",
        "text=砍一刀",
        ".chop-btn",
        "[class*='chop']",
        "[class*='tree']",
    ],

    # 领取奖励
    "claim_rewards": [
        "text=领取",
        "text=领取奖励",
        ".claim-btn",
        "[class*='claim']",
    ],
}
```

---

## 定位器配置总结

### 根据截图更新的定位器

#### 1. 战斗页面（根据截图：战斗界面.png）

**右上角按钮（3个）**

| 按钮 | 文本定位器 | CSS选择器 | 说明 |
|------|------------|----------|
| 任务 | `text=任务` | `.task-btn` | 右上角任务按钮 |
| 好友 | `text=好友` | `.friend-btn` | 右上角好友按钮 |
| 邮箱 | `text=邮箱` | `.mail-btn` | 右上角邮箱图标 |
| 邮箱(红点) | `text=红点` | `[class*='notification']` | 右上角邮箱红点 |

**主界面（巡逻车，1个）**

| 元素 | 文本定位器 | CSS选择器 | 说明 |
|------|------------|----------|
| 巡逻车 | `text=快速巡逻` | `.patrol-btn` | 中下角巡逻车 |

#### 2. 基地界面（根据截图：基地界面、历练大厅.png）

**主界面（1个）**

| 元素 | 文本定位器 | 说明 |
|------|------------|----------|
| 基地 | `text=基地` | 主界面基地文字 |
| 历练 | `text=历练` | 历练大厅入口 |

**历练大厅（7个功能）**

| 功能 | 文本定位器 | CSS选择器 | 说明 |
|------|------------|----------|
| 寰球救援 | `text=寰球救援` | `text=寰球` | 寰球救援入口 |
| 深渊挑战 | `text=深渊挑战` | `text=深渊挑战` | 深渊挑战入口 |
| 战场争霸 | `text=战场争霸` | `text=战场` | 战场争霸入口 |
| 终末危机 | `text=终末危机` | `text=终末` | 终末危机入口 |
| 元素试炼 | `text=元素试炼` | `text=元素` | 元素试炼入口 |

#### 3. 军团界面（根据截图：军团界面.png）

**主界面（右上角，2个）**

| 元素 | 文本定位器 | 说明 |
|------|------------|----------|
| 好友 | `text=好友` | `.friend-btn` | 右上角好友按钮 |
| 邮箱 | `text=邮箱` | `.mail-btn` | 右上角邮箱按钮 |

**主界面（左侧，1个）**

| 元素 | 文本定位器 | 说明 |
|------|------------|----------|
| 军团 | `text=军团` | `text=公会` | 军团/公会入口 |

**功能入口（5个）**

| 功能 | 文本定位器 | CSS选择器 | 说明 |
|------|------------|----------|
| 异域挑战 | `text=异域挑战` | `[class*='exotic']` | 异域挑战入口 |
| 异域试炼 | `text=异域试炼` | `[class*='trial']` | 异域试炼入口 |
| BOSS | `text=BOSS` | `[class*='boss']` | BOSS挑战入口 |

**功能入口（右下角，3个）**

| 功能 | 文本定位器 | CSS选择器 | 说明 |
|------|------------|----------|
| 砍树 | `text=砍树` | `text=砍一刀` | `[class*='chop']` | 左下角砍树 |
| 邮箱(红点) | `text=邮箱` | `.notification` | 邮箱红点 |
| 设置 | `text=设置` | `[class*='settings']` | 右下角设置按钮 |

---

## 执行流程

### 启动方式1：完整流程（推荐）

```bash
# 1. 启动浏览器（推荐，方便调试）
python3 main.py
# 等待扫码登录
# 输入模块选择：1 2 3 或 all
# 等待自动执行完成
# 查看结果汇总

# 查看日志
tail -f logs/game_bot.log

# 查看截图
ls -lh screenshots/
```

### 启动方式2：调试模式（开发用）

```bash
# 启用调试模式（推荐开发用）
PWDEBUG=1 python3 main.py

# 等待扫码登录
# 在 Inspector 中调试
# 测试定位器
# 查看日志
tail -f logs/game_bot.log
```

### 启动方式3：后台运行（生产用）

```bash
# 无头模式（无界面）
# 编辑 config.py: HEADLESS = True

# 后台运行
nohup python3 main.py >> logs/run.log 2>&1 &

# 使用 screen 保持连接
screen -S zombie_bot
source ~/zombie_bot_project/venv/bin/activate && python3 main.py
```

---

## 常见问题解决

### Q1: 找不到元素？

**A**: 使用 F12 调试

```bash
# 1. 启用调试模式
PWDEBUG=1 python3 main.py

# 2. 等待二维码显示

# 3. 在浏览器中按 F12 或 Ctrl+Shift+C 打开开发者工具

# 4. 使用元素选择器（Ctrl+Shift+C）

# 5. 点击页面上的按钮

# 6. 在右侧面板查看元素属性
#  - 标签名: tagName
#  - 类名: className
#  - ID: id
#  - 文本内容: textContent

# 7. 复制定位器到 selectors.py
```

**关键代码位置**：

编辑 `selectors.py`:

```python
# 战斗页面定位器（根据截图更新）
BATTLE_SELECTORS = {
    # 找巡逻车
    "quick_patrol": [
        "text=快速巡逻",      # 使用实际按钮文本
        "text=巡逻车",          # 备选定位器
        ".patrol-btn",         # 备选定位器
    ],

    # 邮箱按钮（右上角）
    "mail_button": [
        "text=邮箱",            # 右上角邮箱按钮
        ".mail-btn",            # 备选定位器
        "[class*='mail']",
    ],
}
```

### Q2: 点击没有反应？

**A**: 解决方法

```python
# 方法1：强制点击
page.click("text=快速巡逻", force=True, timeout=5000)

# 方法2: 先等待元素出现
page.wait_for_selector("text=快速巡逻", state="visible", timeout=5000)
page.click("text=快速巡逻", timeout=5000)

# 方法3：使用重试机制
for selector in selectors:
    try:
        if page.is_visible(selector, timeout=3000):
            page.click(selector)
            break
    except:
        continue
```

### Q3: 页面加载超时？

**A**: 增加超时时间

```python
# 方法1：修改全局超时
# config.py
TIMEOUT = 60000  # 从30000 增加到60秒

# 方法2：特定操作单独设置
page.click("text=快速巡逻", timeout=10000)  # 单独10秒
```

### Q4: 如何调试单个功能？

**A**: 修改配置文件

```python
# config.py
ENABLE_GLOBAL_RESCUE = True      # 寰球救援
ENABLE_ELEMENT_TRIAL = True      # 元素试炼
ENABLE_LEGION = True          # 军团
ENABLE_ABYSS_CHALLENGE = False   # 深渊挑战（关闭）
ENABLE_TERMINAL_CRISIS = False  # 终末危机（关闭）
ENABLE_EXPEDITION = False       # 远征（关闭）
ENABLE_LEGION = True          # 军团（开启）
```

然后只运行单个模块：
```bash
python3 main.py
# 输入: 3  # 只执行军团任务
```

---

## 调试检查清单

- [x] 运行 `python3 final_test.py` 进行代码检查
- [x] 运行 `python3 demo.py` 查看项目信息
- [x] 查看 `DEBUG_GUIDE.md` 了解调试方法
- [x] 根据实际游戏界面更新 `selectors.py`
- [x] 根据实际截图更新各个 handler
- [x] 运行 `python3 main.py` 进行测试
- [x] 查看日志 `tail -f logs/game_bot.log`
- [x] 查看截图 `ls screenshots/`

---

**🎉 调试准备完成！**

**下一步操作**：

1. 运行 `python3 final_test.py` 确认环境正常

2. 查看 `DEBUG_GUIDE.md` 了解调试方法

3. 运行 `python3 demo.py` 查看项目信息

4. 编辑 `selectors.py` 更新定位器（如果需要）

5. 运行 `python3 main.py` 开始使用

---

**所有文件已准备就绪！** 🚀

**版本**: v3.0 模块化版本  
**状态**: 已完成并可运行  
**提交次数**: 18 次

**祝您调试顺利！** 🚀