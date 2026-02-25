"""
基地页面模块
完成任务大厅挑战
"""
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
from logger import setup_logger
from selectors import BASE_SELECTORS, EXPERIENCE_HALL_SELECTORS
import time

logger = setup_logger("BasePage")


class BasePage:
    """基地页面处理器"""

    def __init__(self, page: Page):
        self.page = page
        self.results = {}

    def navigate_to_base(self):
        """导航到基地"""
        logger.info("导航到基地...")

        try:
            if self.page.is_visible("text=基地", timeout=3000):
                logger.info("已在基地")
                return True

            # 点击返回基地按钮
            back_selectors = [
                "text=返回",
                "text=基地",
                ".back-btn",
                "[class*='back']",
            ]

            for selector in back_selectors:
                try:
                    if self.page.is_visible(selector, timeout=2000):
                        self.page.click(selector)
                        time.sleep(2)
                        if self.page.is_visible("text=基地", timeout=3000):
                            logger.info("已返回基地")
                            return True
                except:
                    pass

            logger.warning("无法返回基地")
            return False

        except Exception as e:
            logger.error(f"导航到基地失败: {e}")
            return False

    def enter_experience_hall(self):
        """进入历练大厅"""
        logger.info("进入历练大厅...")

        try:
            if self.page.is_visible("text=历练大厅", timeout=3000):
                logger.info("已在历练大厅")
                return True

            # 点击历练按钮
            experience_btn = "text=历练"
            if self.page.is_visible(experience_btn, timeout=5000):
                self.page.click(experience_btn)
                logger.info("已点击历练按钮")
                time.sleep(2)

                if self.page.is_visible("text=历练大厅", timeout=5000):
                    logger.info("已进入历练大厅")
                    return True

            logger.warning("无法进入历练大厅")
            return False

        except Exception as e:
            logger.error(f"进入历练大厅失败: {e}")
            return False

    def abyss_challenge(self):
        """深渊挑战 - 第一把秒退，剩下两次扫荡"""
        logger.info("深渊挑战...")

        try:
            # 进入深渊挑战
            abyss_btn = "text=深渊挑战"
            if not self.page.is_visible(abyss_btn, timeout=5000):
                logger.warning("未找到深渊挑战入口")
                self.results['深渊挑战'] = "失败（未找到入口）"
                return False

            self.page.click(abyss_btn)
            time.sleep(2)

            # 第一把：秒退
            logger.info("深渊挑战第1把：秒退")
            start_selectors = ["text=挑战", "text=开始"]
            for selector in start_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        time.sleep(5)  # 等待5秒后退出

                        # 退出
                        exit_selectors = ["text=退出", "text=返回"]
                        for exit_btn in exit_selectors:
                            try:
                                if self.page.is_visible(exit_btn, timeout=2000):
                                    self.page.click(exit_btn)
                                    time.sleep(1)
                                    break
                            except:
                                pass
                        break
                except:
                    pass

            # 第二、三把：扫荡
            logger.info("深渊挑战第2、3把：扫荡")
            for i in range(2):
                logger.info(f"扫荡第 {i+2} 把")
                sweep_selectors = ["text=扫荡", "text=快速挑战"]
                for selector in sweep_selectors:
                    try:
                        if self.page.is_visible(selector, timeout=3000):
                            self.page.click(selector)
                            time.sleep(2)

                            # 确认
                            confirm_selectors = ["text=确认", "text=确定"]
                            for confirm in confirm_selectors:
                                try:
                                    if self.page.is_visible(confirm, timeout=1000):
                                        self.page.click(confirm)
                                        time.sleep(1)
                                        break
                                except:
                                    pass
                            break
                    except:
                        pass
                time.sleep(2)

            self.results['深渊挑战'] = "成功"
            logger.info("深渊挑战完成")
            return True

        except Exception as e:
            logger.error(f"深渊挑战失败: {e}")
            self.results['深渊挑战'] = "失败"
            return False

    def battlefield_arena(self):
        """战场争霸 - 扫荡5次"""
        logger.info("战场争霸...")

        try:
            # 进入战场争霸
            arena_btn = "text=战场争霸"
            if not self.page.is_visible(arena_btn, timeout=5000):
                logger.warning("未找到战场争霸入口")
                self.results['战场争霸'] = "失败（未找到入口）"
                return False

            self.page.click(arena_btn)
            time.sleep(2)

            # 扫荡5次
            logger.info("扫荡5次战场争霸")
            sweep_count = 0
            for i in range(5):
                logger.info(f"第 {i+1}/5 次扫荡")
                sweep_selectors = ["text=扫荡", "text=挑战"]
                for selector in sweep_selectors:
                    try:
                        if self.page.is_visible(selector, timeout=3000):
                            self.page.click(selector)
                            time.sleep(2)

                            # 确认
                            confirm_selectors = ["text=确认", "text=确定"]
                            for confirm in confirm_selectors:
                                try:
                                    if self.page.is_visible(confirm, timeout=1000):
                                        self.page.click(confirm)
                                        time.sleep(1)
                                        break
                                except:
                                    pass
                            sweep_count += 1
                            break
                    except:
                        pass
                time.sleep(2)

            self.results['战场争霸'] = f"成功 {sweep_count}/5 次"
            logger.info(f"战场争霸完成: {sweep_count}/5 次")
            return True

        except Exception as e:
            logger.error(f"战场争霸失败: {e}")
            self.results['战场争霸'] = "失败"
            return False

    def terminal_crisis(self):
        """终末危机 - 扫荡1次"""
        logger.info("终末危机...")

        try:
            # 进入终末危机
            crisis_btn = "text=终末危机"
            if not self.page.is_visible(crisis_btn, timeout=5000):
                logger.warning("未找到终末危机入口")
                self.results['终末危机'] = "失败（未找到入口）"
                return False

            self.page.click(crisis_btn)
            time.sleep(2)

            # 扫荡1次
            logger.info("扫荡1次终末危机")
            sweep_selectors = ["text=扫荡", "text=挑战"]
            for selector in sweep_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        time.sleep(2)

                        # 确认
                        confirm_selectors = ["text=确认", "text=确定"]
                        for confirm in confirm_selectors:
                            try:
                                if self.page.is_visible(confirm, timeout=1000):
                                    self.page.click(confirm)
                                    time.sleep(1)
                                    break
                            except:
                                pass
                        break
                except:
                    pass

            self.results['终末危机'] = "成功"
            logger.info("终末危机完成")
            return True

        except Exception as e:
            logger.error(f"终末危机失败: {e}")
            self.results['终末危机'] = "失败"
            return False

    def element_trial(self):
        """元素试炼 - 爬塔10次，领取挂机奖励"""
        logger.info("元素试炼...")

        try:
            # 进入元素试炼
            element_btn = "text=元素试炼"
            if not self.page.is_visible(element_btn, timeout=5000):
                logger.warning("未找到元素试炼入口")
                self.results['元素试炼'] = "失败（未找到入口）"
                return False

            self.page.click(element_btn)
            time.sleep(2)

            # 领取挂机奖励
            logger.info("领取挂机奖励...")
            idle_selectors = [
                "text=挂机奖励",
                "text=领取",
                ".idle-reward-btn",
            ]
            for selector in idle_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info("已点击挂机奖励按钮")
                        time.sleep(2)
                        break
                except:
                    pass

            # 爬塔10次（挑战）
            logger.info("元素试炼爬塔10次")
            challenge_count = 0
            for i in range(10):
                logger.info(f"第 {i+1}/10 次挑战")
                challenge_selectors = ["text=挑战", "text=扫荡"]
                for selector in challenge_selectors:
                    try:
                        if self.page.is_visible(selector, timeout=3000):
                            self.page.click(selector)
                            time.sleep(2)

                            # 确认
                            confirm_selectors = ["text=确认", "text=确定"]
                            for confirm in confirm_selectors:
                                try:
                                    if self.page.is_visible(confirm, timeout=1000):
                                        self.page.click(confirm)
                                        time.sleep(1)
                                        break
                                except:
                                    pass
                            challenge_count += 1
                            break
                    except:
                        pass
                time.sleep(2)

            self.results['元素试炼'] = f"爬塔 {challenge_count}/10 次"
            logger.info(f"元素试炼完成: {challenge_count}/10 次")
            return True

        except Exception as e:
            logger.error(f"元素试炼失败: {e}")
            self.results['元素试炼'] = "失败"
            return False

    def execute(self):
        """执行基地页面所有任务"""
        logger.info("========== 开始执行基地页面任务 ==========")

        try:
            # 1. 导航到基地
            self.navigate_to_base()
            time.sleep(1)

            # 2. 进入历练大厅
            if not self.enter_experience_hall():
                logger.warning("无法进入历练大厅")
                return False
            time.sleep(1)

            # 3. 深渊挑战
            self.abyss_challenge()
            time.sleep(1)

            # 4. 战场争霸
            self.battlefield_arena()
            time.sleep(1)

            # 5. 终末危机
            self.terminal_crisis()
            time.sleep(1)

            # 6. 元素试炼
            self.element_trial()
            time.sleep(1)

            logger.info("========== 基地页面任务执行完成 ==========")
            return True

        except Exception as e:
            logger.error(f"执行基地页面任务时出错: {e}", exc_info=True)
            return False

    def get_result_details(self):
        """获取执行结果详情"""
        return self.results
