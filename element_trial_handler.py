"""
元素试炼处理器 - 根据实际游戏界面更新
包含挂机奖励领取功能
"""
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
from logger import setup_logger
from selectors import ELEMENT_TRIAL_SELECTORS, EXPERIENCE_HALL_SELECTORS, TASK_CONFIG
import time

logger = setup_logger("ElementTrialHandler")


class ElementTrialHandler:
    """元素试炼处理器"""

    def __init__(self, page: Page):
        self.page = page
        self.selectors = ELEMENT_TRIAL_SELECTORS
        self.experience_selectors = EXPERIENCE_HALL_SELECTORS
        self.config = TASK_CONFIG.get("element_trial", {})

    def navigate_to_experience_hall(self):
        """导航到历练大厅"""
        logger.info("导航到历练大厅...")

        try:
            if self.page.is_visible("text=历练大厅", timeout=3000):
                logger.info("已在历练大厅")
                return True

            experience_btn = self.experience_selectors.get("experience_entrance")
            if experience_btn:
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
            logger.error(f"导航到历练大厅失败: {e}")
            return False

    def enter_element_trial(self):
        """进入元素试炼"""
        logger.info("进入元素试炼...")

        try:
            trial_btn = self.selectors.get("entrance")
            if trial_btn:
                if self.page.is_visible(trial_btn, timeout=5000):
                    self.page.click(trial_btn)
                    logger.info("已点击元素试炼")
                    time.sleep(3)

                    if self.page.is_visible("text=元素试炼", timeout=5000):
                        logger.info("已进入元素试炼")
                        return True

            logger.warning("无法进入元素试炼")
            return False

        except Exception as e:
            logger.error(f"进入元素试炼失败: {e}")
            return False

    def collect_idle_rewards(self):
        """领取挂机奖励"""
        if not self.config.get("collect_idle_rewards", True):
            return

        logger.info("领取挂机奖励...")

        try:
            # 查找挂机奖励按钮
            idle_selectors = [
                "text=挂机奖励",
                "text=领取",
                ".idle-reward-btn",
                "[class*='idle']",
            ]

            collected = False
            for selector in idle_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击挂机奖励按钮: {selector}")
                        time.sleep(2)

                        # 检查是否成功领取
                        if self.page.is_visible("text=领取成功", timeout=3000):
                            logger.info("挂机奖励领取成功")
                            collected = True
                            break

                        # 点击确认（如果有弹窗）
                        confirm_selectors = ["text=确定", "text=确认"]
                        for confirm in confirm_selectors:
                            try:
                                if self.page.is_visible(confirm, timeout=1000):
                                    self.page.click(confirm)
                                    time.sleep(1)
                            except:
                                pass

                except:
                    pass

            if collected:
                logger.info("挂机奖励领取完成")
            else:
                logger.info("没有可领取的挂机奖励")

        except Exception as e:
            logger.debug(f"领取挂机奖励时出错: {e}")

    def enter_core_trial(self):
        """进入核心试炼"""
        if not self.config.get("core_trial", {}).get("enabled", True):
            return False

        logger.info("进入核心试炼...")

        try:
            core_btn = self.selectors.get("core_trial")
            if core_btn:
                if self.page.is_visible(core_btn, timeout=5000):
                    self.page.click(core_btn)
                    logger.info("已点击核心试炼")
                    time.sleep(3)

                    if self.page.is_visible("text=核心试炼", timeout=5000):
                        logger.info("已进入核心试炼")
                        return True

            logger.warning("无法进入核心试炼")
            return False

        except Exception as e:
            logger.error(f"进入核心试炼失败: {e}")
            return False

    def auto_challenge(self):
        """自动挑战"""
        if not self.config.get("core_trial", {}).get("auto_challenge", True):
            return

        logger.info("开始自动挑战...")

        try:
            challenge_selectors = [
                "text=挑战",
                "text=开始",
            ]

            for selector in challenge_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击挑战按钮: {selector}")
                        time.sleep(2)
                        return True
                except:
                    pass

            logger.info("未找到挑战按钮")
            return False

        except Exception as e:
            logger.debug(f"自动挑战时出错: {e}")
            return False

    def wait_for_challenge_complete(self):
        """等待挑战完成"""
        logger.info("等待挑战完成...")

        try:
            # 等待战斗结束
            end_selectors = [
                "text=战斗结束",
                "text=胜利",
                "text=失败",
                "text=完成",
            ]

            for selector in end_selectors:
                try:
                    if self.page.is_visible(selector, timeout=60000):
                        logger.info(f"检测到挑战结束: {selector}")
                        time.sleep(2)
                        return True
                except:
                    pass

            logger.info("挑战完成（未检测到结束标识）")
            return True

        except Exception as e:
            logger.debug(f"等待挑战完成时出错: {e}")
            return False

    def handle_challenge_result(self):
        """处理挑战结果"""
        logger.info("处理挑战结果...")

        try:
            confirm_selectors = [
                "text=确定",
                "text=确认",
                "text=继续",
            ]

            for selector in confirm_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击: {selector}")
                        time.sleep(2)
                        return True
                except:
                    pass

        except Exception as e:
            logger.debug(f"处理挑战结果时出错: {e}")

    def exit_element_trial(self):
        """退出元素试炼"""
        logger.info("退出元素试炼...")

        try:
            back_selectors = [
                "text=返回",
                "text=退出",
                ".back-btn",
                "[class*='back']",
            ]

            for selector in back_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info("已点击返回按钮")
                        time.sleep(2)
                        return True
                except:
                    pass

            logger.info("未找到返回按钮，继续执行")
            return True

        except Exception as e:
            logger.warning(f"退出元素试炼时出错: {e}")
            return False

    def execute(self):
        """执行完整的元素试炼任务流程"""
        if not self.config.get("enabled", True):
            logger.info("元素试炼任务未启用")
            return False

        logger.info("========== 开始执行元素试炼任务 ==========")

        try:
            # 1. 导航到历练大厅
            if not self.navigate_to_experience_hall():
                logger.warning("无法进入历练大厅，跳过此任务")
                return False

            # 2. 进入元素试炼
            if not self.enter_element_trial():
                logger.warning("无法进入元素试炼，跳过此任务")
                return False

            # 3. 领取挂机奖励
            self.collect_idle_rewards()

            # 4. 进入核心试炼（如果启用）
            if self.enter_core_trial():
                # 5. 自动挑战
                self.auto_challenge()

                # 6. 等待挑战完成
                self.wait_for_challenge_complete()

                # 7. 处理挑战结果
                self.handle_challenge_result()

            # 8. 退出元素试炼
            self.exit_element_trial()

            logger.info("========== 元素试炼任务执行完成 ==========")
            return True

        except Exception as e:
            logger.error(f"执行元素试炼任务时出错: {e}", exc_info=True)
            return False
