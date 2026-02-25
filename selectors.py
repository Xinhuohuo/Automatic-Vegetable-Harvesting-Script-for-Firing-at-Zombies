"""
向僵尸开炮游戏 - 元素定位器配置（更新版）
支持三大模块：战斗、基地、军团
"""

# ========== 登录相关定位器 ==========
LOGIN_SELECTORS = {
    "qr_code_container": ".qr-code, img[src*='qrcode'], canvas",
    "login_success_indicators": [
        ".base-container",
        "text=基地",
        "text=历练",
        "text=远征",
        "text=军团",
    ],
    "login_url_keywords": ["login", "qrcode"],
    "game_url_keywords": ["game", "index", "main"],
}


# ========== 战斗页面相关定位器 ==========
BATTLE_SELECTORS = {
    # 战斗页面入口
    "battle_entrance": [
        "text=战斗",
        "text=征战",
        ".battle-btn",
        "[class*='battle']",
    ],

    # 扫荡按钮
    "sweep": [
        "text=扫荡",
        "text=扫荡副本",
        ".sweep-btn",
        "[class*='sweep']",
    ],

    # 组队按钮
    "team": [
        "text=组队",
        "text=多人",
        ".team-btn",
        "[class*='team']",
    ],

    # 装备按钮
    "equipment": [
        "text=装备",
        "text=强化",
        ".equipment-btn",
        "[class*='equip']",
    ],

    # 升级按钮
    "upgrade": [
        "text=一键升级",
        "text=强化",
        "text=升级",
        ".upgrade-btn",
        "[class*='upgrade']",
    ],

    # 活跃度按钮
    "activity": [
        "text=活跃度",
        "text=活跃",
        ".activity-btn",
        "[class*='activity']",
    ],

    # 邮箱按钮
    "mail": [
        "text=邮箱",
        "text=邮件",
        ".mail-btn",
        "[class*='mail']",
    ],

    # 领取奖励按钮
    "claim_all": [
        "text=一键领取",
        "text=领取奖励",
        ".claim-all-btn",
        "[class*='claim']",
    ],
}


# ========== 基地页面相关定位器 ==========
BASE_SELECTORS = {
    # 基地界面标识
    "base_indicator": "text=基地",

    # 返回基地
    "back_to_base": [
        "text=返回",
        "text=基地",
        ".back-btn",
        "[class*='back']",
    ],

    # 历练大厅
    "experience_hall": [
        "text=历练",
        "text=历练大厅",
        ".experience-btn",
        "[class*='experience']",
    ],
}


# ========== 历练大厅相关定位器 ==========
EXPERIENCE_HALL_SELECTORS = {
    # 历练大厅标识
    "experience_hall_indicator": "text=历练大厅",

    # 各个功能入口
    "functions": {
        "abyss_challenge": "text=深渊挑战",  # 深渊挑战
        "battlefield_arena": "text=战场争霸",  # 战场争霸
        "terminal_crisis": "text=终末危机",  # 终末危机
        "element_trial": "text=元素试炼",  # 元素试炼
    },

    # 挑战/扫荡按钮
    "action_buttons": [
        "text=挑战",
        "text=扫荡",
        "text=快速挑战",
        ".challenge-btn",
        "[class*='challenge']",
    ],

    # 挂机奖励
    "idle_rewards": [
        "text=挂机奖励",
        "text=领取",
        ".idle-reward-btn",
        "[class*='idle']",
    ],

    # 确认按钮
    "confirm": [
        "text=确认",
        "text=确定",
        ".confirm-btn",
    ],
}


# ========== 军团页面相关定位器 ==========
LEGION_SELECTORS = {
    # 军团页面入口
    "legion_entrance": [
        "text=军团",
        "text=公会",
        ".legion-btn",
        "[class*='legion']",
    ],

    # 异域挑战
    "exotic_challenge": "text=异域挑战",

    # 军团BOSS
    "legion_boss": [
        "text=军团BOSS",
        "text=BOSS",
        "text=挑战BOSS",
        ".boss-btn",
        "[class*='boss']",
    ],

    # 砍树
    "chop_tree": [
        "text=砍树",
        "text=砍一刀",
        "text=军团树",
        ".chop-btn",
        "[class*='chop']",
        "[class*='tree']",
    ],

    # 领取奖励
    "claim_rewards": [
        "text=领取",
        "text=领取奖励",
        ".claim-btn",
    ],
}


# ========== 通用定位器 ==========
COMMON_SELECTORS = {
    # 确认按钮
    "confirm": "text=确认, text=确定, .confirm-btn",

    # 取消按钮
    "cancel": "text=取消, .cancel-btn",

    # 关闭按钮
    "close": "text=关闭, .close-btn, [class*='close']",

    # 开始/挑战按钮
    "start": [
        "text=开始",
        "text=挑战",
        ".start-btn",
        ".challenge-btn",
    ],

    # 退出/返回按钮
    "exit": [
        "text=退出",
        "text=返回",
        ".exit-btn",
        ".back-btn",
        "[class*='exit']",
        "[class*='back']",
    ],

    # 加载中
    "loading": ".loading, [class*='loading'], .spinner",

    # 弹窗遮罩
    "modal_mask": ".modal-mask, [class*='mask']",
}


# ========== 定位器使用说明 ==========
SELECTOR_USAGE = """
定位器使用说明：

1. 文本定位（优先使用）
   - 示例: "text=深渊挑战", "text=扫荡"
   - 优点: 简单直观，不易变化

2. CSS选择器
   - 示例: ".class-name", "#id-name", "button.btn"
   - 优点: 灵活强大，可以组合

3. 组合定位
   - 示例: "button:has-text('领取')"
   - 优点: 更精确

4. 多个备选定位器
   - 代码会依次尝试，直到找到可用的

模块定位器说明：
- BATTLE_SELECTORS: 战斗页面所有元素
- BASE_SELECTORS: 基地页面基础元素
- EXPERIENCE_HALL_SELECTORS: 历练大厅所有功能
- LEGION_SELECTORS: 军团页面所有元素
- COMMON_SELECTORS: 通用按钮和控件
"""


# ========== 调试配置 ==========
DEBUG_CONFIG = {
    "save_screenshots": True,
    "screenshot_dir": "screenshots",
    "log_level": "INFO",
    "slow_mo": 100,  # 操作延迟（毫秒）
    "wait_timeout": 30000,  # 等待超时（毫秒）
}
