"""
寰球救援处理器 - 根据实际游戏界面更新
"""
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
from logger import setup_logger
from selectors import GLOBAL_RESCUE_SELECTORS, EXPERIENCE_HALL_SELECTORS, TASK_CONFIG
import time

logger = setup_logger("GlobalRescueHandler")


class GlobalRescueHandler:
    """寰球救援处理器"""

    def __init__(self, page: Page):
        self.page = page
        self.selectors = GLOBAL_RESCUE_SELECTORS
        self.experience_selectors = EXPERIENCE_HALL_SELECTORS
        self.config = TASK_CONFIG.get("global_rescue", {})
        self.battle_round = 0

    def navigate_to_experience_hall(self):
        """导航到历练大厅"""
        logger.info("导航到历练大厅...")

        try:
            # 检查是否已在历练大厅
            if self.page.is_visible("text=历练大厅", timeout=3000):
                logger.info("已在历练大厅")
                return True

            # 点击历练按钮
            experience_btn = self.experience_selectors.get("experience_entrance")
            if experience_btn:
                if self.page.is_visible(experience_btn, timeout=5000):
                    self.page.click(experience_btn)
                    logger.info("已点击历练按钮")
                    time.sleep(2)

                    # 检查是否进入历练大厅
                    if self.page.is_visible("text=历练大厅", timeout=5000):
                        logger.info("已进入历练大厅")
                        return True

            logger.warning("无法进入历练大厅")
            return False

        except Exception as e:
            logger.error(f"导航到历练大厅失败: {e}")
            return False

    def enter_global_rescue(self):
        """进入寰球救援"""
        logger.info("进入寰球救援...")

        try:
            # 查找寰球救援入口
            rescue_btn = self.selectors.get("entrance")
            if rescue_btn:
                if self.page.is_visible(rescue_btn, timeout=5000):
                    self.page.click(rescue_btn)
                    logger.info("已点击寰球救援")
                    time.sleep(3)

                    # 检查是否成功进入
                    if self.page.is_visible("text=寰球救援", timeout=5000):
                        logger.info("已成功进入寰球救援")
                        return True

            logger.warning("无法进入寰球救援")
            return False

        except Exception as e:
            logger.error(f"进入寰球救援失败: {e}")
            return False

    def start_battle(self):
        """开始战斗"""
        logger.info("开始战斗...")

        try:
            # 查找开始战斗按钮
            start_btn = self.selectors.get("start_battle")
            if start_btn:
                # 尝试多个可能的定位器
                possible_selectors = [
                    "text=开始战斗",
                    "text=开始",
                    "text=挑战",
                ]

                for selector in possible_selectors:
                    try:
                        if self.page.is_visible(selector, timeout=2000):
                            self.page.click(selector)
                            logger.info(f"已点击开始战斗按钮: {selector}")
                            time.sleep(2)
                            return True
                    except:
                        pass

            logger.warning("未找到开始战斗按钮")
            return False

        except Exception as e:
            logger.error(f"开始战斗失败: {e}")
            return False

    def enable_auto_battle(self):
        """启用自动战斗"""
        if not self.config.get("auto_battle", True):
            return

        logger.info("启用自动战斗...")

        try:
            auto_selectors = [
                "text=自动",
                "[class*='auto']",
            ]

            for selector in auto_selectors:
                try:
                    if self.page.is_visible(selector, timeout=2000):
                        self.page.click(selector)
                        logger.info("已启用自动战斗")
                        time.sleep(1)
                        return True
                except:
                    pass

        except Exception as e:
            logger.debug(f"启用自动战斗时出错: {e}")

    def enable_speed_up(self):
        """启用加速"""
        if not self.config.get("use_speed_up", True):
            return

        logger.info("启用加速...")

        try:
            speed_selectors = [
                "text=加速",
                "[class*='speed']",
            ]

            for selector in speed_selectors:
                try:
                    if self.page.is_visible(selector, timeout=2000):
                        self.page.click(selector)
                        logger.info("已启用加速")
                        time.sleep(1)
                        return True
                except:
                    pass

        except Exception as e:
            logger.debug(f"启用加速时出错: {e}")

    def wait_for_battle_end(self):
        """等待战斗结束"""
        logger.info("等待战斗结束...")

        max_rounds = self.config.get("max_rounds", 10)
        self.battle_round = 0

        while self.battle_round < max_rounds:
            self.battle_round += 1
            logger.info(f"=== 第 {self.battle_round} 轮战斗 ===")

            try:
                # 等待战斗结束（最多等待60秒）
                end_indicators = self.selectors.get("battle_end_indicators", [])

                battle_ended = False
                for indicator in end_indicators:
                    try:
                        if self.page.is_visible(indicator, timeout=5000):
                            logger.info(f"检测到战斗结束标识: {indicator}")
                            battle_ended = True
                            break
                    except:
                        pass

                if battle_ended:
                    time.sleep(2)
                    return True

                # 检查是否需要继续战斗
                time.sleep(10)  # 每10秒检查一次

            except Exception as e:
                logger.debug(f"等待战斗结束时出错: {e}")
                time.sleep(5)

        logger.info("达到最大战斗轮数")
        return False

    def handle_battle_result(self):
        """处理战斗结果"""
        logger.info("处理战斗结果...")

        try:
            # 查找下一关或继续按钮
            next_btn = self.selectors.get("next_level")
            if next_btn:
                possible_selectors = [
                    "text=下一关",
                    "text=继续",
                    "text=确定",
                ]

                for selector in possible_selectors:
                    try:
                        if self.page.is_visible(selector, timeout=3000):
                            self.page.click(selector)
                            logger.info(f"已点击: {selector}")
                            time.sleep(2)
                            return True
                    except:
                        pass

        except Exception as e:
            logger.debug(f"处理战斗结果时出错: {e}")

        return False

    def exit_global_rescue(self):
        """退出寰球救援"""
        logger.info("退出寰球救援...")

        try:
            # 查找返回或退出按钮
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
            logger.warning(f"退出寰球救援时出错: {e}")
            return False

    def execute(self):
        """执行完整的寰球救援任务流程"""
        if not self.config.get("enabled", True):
            logger.info("寰球救援任务未启用")
            return False

        logger.info("========== 开始执行寰球救援任务 ==========")

        try:
            # 1. 导航到历练大厅
            if not self.navigate_to_experience_hall():
                logger.warning("无法进入历练大厅，跳过此任务")
                return False

            # 2. 进入寰球救援
            if not self.enter_global_rescue():
                logger.warning("无法进入寰球救援，跳过此任务")
                return False

            # 3. 开始战斗
            if not self.start_battle():
                logger.warning("无法开始战斗")
                return False

            # 4. 启用自动战斗
            self.enable_auto_battle()

            # 5. 启用加速
            self.enable_speed_up()

            # 6. 等待战斗结束
            self.wait_for_battle_end()

            # 7. 处理战斗结果
            self.handle_battle_result()

            # 8. 退出寰球救援
            self.exit_global_rescue()

            logger.info("========== 寰球救援任务执行完成 ==========")
            return True

        except Exception as e:
            logger.error(f"执行寰球救援任务时出错: {e}", exc_info=True)
            return False
