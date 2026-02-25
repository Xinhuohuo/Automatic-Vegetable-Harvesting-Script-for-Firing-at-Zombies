"""
军团页面模块
完成军团日常任务
"""
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
from logger import setup_logger
from selectors import LEGION_SELECTORS
import time

logger = setup_logger("LegionPage")


class LegionPage:
    """军团页面处理器"""

    def __init__(self, page: Page):
        self.page = page
        self.results = {}

    def navigate_to_legion(self):
        """导航到军团页面"""
        logger.info("导航到军团页面...")

        try:
            # 检查是否已在军团页面
            if self.page.is_visible("text=军团", timeout=3000):
                logger.info("已在军团页面")
                return True

            # 点击军团按钮
            legion_selectors = [
                "text=军团",
                "text=公会",
                ".legion-btn",
                "[class*='legion']",
            ]

            for selector in legion_selectors:
                try:
                    if self.page.is_visible(selector, timeout=5000):
                        self.page.click(selector)
                        logger.info(f"已点击军团按钮: {selector}")
                        time.sleep(2)

                        if self.page.is_visible("text=军团", timeout=5000):
                            logger.info("已进入军团页面")
                            return True
                except:
                    pass

            logger.warning("无法进入军团页面")
            return False

        except Exception as e:
            logger.error(f"导航到军团页面失败: {e}")
            return False

    def exotic_challenge(self):
        """异域挑战 - 扫荡2次，领取奖励2次"""
        logger.info("异域挑战...")

        try:
            # 进入异域挑战
            exotic_btn = "text=异域挑战"
            if not self.page.is_visible(exotic_btn, timeout=5000):
                logger.warning("未找到异域挑战入口")
                self.results['异域挑战'] = "失败（未找到入口）"
                return False

            self.page.click(exotic_btn)
            time.sleep(2)

            # 扫荡2次
            logger.info("扫荡2次异域挑战")
            sweep_count = 0
            for i in range(2):
                logger.info(f"第 {i+1}/2 次扫荡")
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

            # 领取奖励2次
            logger.info("领取奖励2次")
            reward_count = 0
            for i in range(2):
                logger.info(f"第 {i+1}/2 次领取奖励")
                reward_selectors = ["text=领取", "text=领取奖励"]
                for selector in reward_selectors:
                    try:
                        if self.page.is_visible(selector, timeout=3000):
                            self.page.click(selector)
                            time.sleep(2)
                            reward_count += 1
                            break
                    except:
                        pass
                time.sleep(1)

            self.results['异域挑战'] = f"扫荡 {sweep_count}/2 次，领取奖励 {reward_count}/2 次"
            logger.info(f"异域挑战完成：扫荡 {sweep_count}/2 次，领取奖励 {reward_count}/2 次")
            return True

        except Exception as e:
            logger.error(f"异域挑战失败: {e}")
            self.results['异域挑战'] = "失败"
            return False

    def chop_tree(self):
        """每日砍一刀"""
        logger.info("每日砍一刀...")

        try:
            # 查找砍树按钮
            chop_selectors = [
                "text=砍树",
                "text=砍一刀",
                "text=军团树",
                ".chop-btn",
                "[class*='chop']",
                "[class*='tree']",
            ]

            success = False
            for selector in chop_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击砍树按钮: {selector}")
                        time.sleep(2)
                        success = True
                        break
                except:
                    pass

            if success:
                self.results['砍树'] = "成功"
                logger.info("砍树完成")
            else:
                self.results['砍树'] = "失败（未找到砍树入口）"
                logger.warning("未找到砍树入口")

            return True

        except Exception as e:
            logger.error(f"砍树失败: {e}")
            self.results['砍树'] = "失败"
            return False

    def legion_boss(self):
        """军团BOSS（可选）"""
        logger.info("军团BOSS...")

        try:
            # 查找军团BOSS按钮
            boss_selectors = [
                "text=军团BOSS",
                "text=BOSS",
                "text=挑战BOSS",
                ".boss-btn",
                "[class*='boss']",
            ]

            success = False
            for selector in boss_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击军团BOSS按钮: {selector}")
                        time.sleep(2)

                        # 挑战BOSS
                        challenge_selectors = ["text=挑战", "text=开始"]
                        for challenge in challenge_selectors:
                            try:
                                if self.page.is_visible(challenge, timeout=2000):
                                    self.page.click(challenge)
                                    time.sleep(5)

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

                                    success = True
                                    break
                            except:
                                pass

                        if success:
                            break

                except:
                    pass

            if success:
                self.results['军团BOSS'] = "成功"
                logger.info("军团BOSS挑战完成")
            else:
                self.results['军团BOSS'] = "跳过（未找到入口或已完成）"
                logger.info("跳过军团BOSS")

            return True

        except Exception as e:
            logger.error(f"军团BOSS挑战失败: {e}")
            self.results['军团BOSS'] = "失败"
            return False

    def execute(self):
        """执行军团页面所有任务"""
        logger.info("========== 开始执行军团页面任务 ==========")

        try:
            # 1. 导航到军团页面
            if not self.navigate_to_legion():
                logger.warning("无法进入军团页面")
                return False

            # 2. 异域挑战
            self.exotic_challenge()
            time.sleep(1)

            # 3. 每日砍一刀
            self.chop_tree()
            time.sleep(1)

            # 4. 军团BOSS（可选）
            self.legion_boss()
            time.sleep(1)

            logger.info("========== 军团页面任务执行完成 ==========")
            return True

        except Exception as e:
            logger.error(f"执行军团页面任务时出错: {e}", exc_info=True)
            return False

    def get_result_details(self):
        """获取执行结果详情"""
        return self.results
