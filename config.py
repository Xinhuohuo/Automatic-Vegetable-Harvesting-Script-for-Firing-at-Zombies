"""
配置文件 - 根据实际游戏更新
"""
import os

class Config:
    """配置类"""

    # 游戏登录链接
    GAME_URL = "https://www.wanyiwan.top/game/xjskp2060170000353846"

    # 浏览器配置
    BROWSER_TYPE = "chromium"
    HEADLESS = False  # 是否无头模式
    SLOW_MO = 100  # 操作延迟（毫秒），用于调试

    # 超时配置（单位：毫秒）
    TIMEOUT = 30000  # 默认超时
    NAVIGATION_TIMEOUT = 60000  # 页面导航超时
    LOGIN_TIMEOUT = 300000  # 登录等待超时（5分钟）

    # 等待配置
    WAIT_FOR_LOGIN_INTERVAL = 2000  # 检查登录状态的间隔（毫秒）

    # 截图配置
    SAVE_SCREENSHOTS = True  # 是否保存截图
    SCREENSHOT_DIR = "screenshots"  # 截图保存目录

    # 日志配置
    LOG_LEVEL = "INFO"  # 日志级别: DEBUG, INFO, WARNING, ERROR
    LOG_FILE = "logs/game_bot.log"  # 日志文件路径

    # ========== 任务配置 ==========
    
    # 是否启用寰球救援
    ENABLE_GLOBAL_RESCUE = True

    # 是否启用元素试炼
    ENABLE_ELEMENT_TRIAL = True

    # 是否启用深渊挑战
    ENABLE_ABYSS_CHALLENGE = False

    # 是否启用终末危机
    ENABLE_TERMINAL_CRISIS = False

    # 是否启用远征
    ENABLE_EXPEDITION = False

    # 是否启用军团
    ENABLE_LEGION = False

    # ========== 任务详细配置 ==========

    # 寰球救援配置
    GLOBAL_RESCUE_CONFIG = {
        "max_rounds": 10,  # 最大战斗轮次
        "auto_battle": True,  # 自动战斗
        "use_speed_up": True,  # 使用加速
    }

    # 元素试炼配置
    ELEMENT_TRIAL_CONFIG = {
        "collect_idle_rewards": True,  # 领取挂机奖励
        "core_trial": {
            "enabled": True,  # 启用核心试炼
            "auto_challenge": True,  # 自动挑战
            "max_challenges": 5,  # 最大挑战次数
        },
    }

    # 深渊挑战配置
    ABYSS_CHALLENGE_CONFIG = {
        "auto_sweep": False,  # 自动扫荡
        "max_sweeps": 3,  # 最大扫荡次数
    }

    # 终末危机配置
    TERMINAL_CRISIS_CONFIG = {
        "auto_challenge": False,  # 自动挑战
    }

    # 远征配置
    EXPEDITION_CONFIG = {
        "auto_sweep": False,  # 自动扫荡
        "collect_rewards": True,  # 领取奖励
    }

    # 军团配置
    LEGION_CONFIG = {
        "boss_challenge": False,  # 挑战军团BOSS
        "collect_contribution": True,  # 领取贡献
    }

    @classmethod
    def create_dirs(cls):
        """创建必要的目录"""
        if cls.SAVE_SCREENSHOTS:
            os.makedirs(cls.SCREENSHOT_DIR, exist_ok=True)
        os.path.dirname(cls.LOG_FILE) and os.makedirs(
            os.path.dirname(cls.LOG_FILE), exist_ok=True
        )

    @classmethod
    def get_all_tasks(cls):
        """获取所有启用的任务"""
        tasks = []

        if cls.ENABLE_GLOBAL_RESCUE:
            tasks.append({
                "name": "寰球救援",
                "enabled": True,
                "config": cls.GLOBAL_RESCUE_CONFIG,
            })

        if cls.ENABLE_ELEMENT_TRIAL:
            tasks.append({
                "name": "元素试炼",
                "enabled": True,
                "config": cls.ELEMENT_TRIAL_CONFIG,
            })

        if cls.ENABLE_ABYSS_CHALLENGE:
            tasks.append({
                "name": "深渊挑战",
                "enabled": True,
                "config": cls.ABYSS_CHALLENGE_CONFIG,
            })

        if cls.ENABLE_TERMINAL_CRISIS:
            tasks.append({
                "name": "终末危机",
                "enabled": True,
                "config": cls.TERMINAL_CRISIS_CONFIG,
            })

        if cls.ENABLE_EXPEDITION:
            tasks.append({
                "name": "远征",
                "enabled": True,
                "config": cls.EXPEDITION_CONFIG,
            })

        if cls.ENABLE_LEGION:
            tasks.append({
                "name": "军团",
                "enabled": True,
                "config": cls.LEGION_CONFIG,
            })

        return tasks
