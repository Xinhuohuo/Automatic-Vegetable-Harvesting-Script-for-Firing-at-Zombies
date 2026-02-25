"""
战斗页面模块 - 根据实际界面更新
完成每日活跃度任务
"""
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
from logger import setup_logger
import time

logger = setup_logger("BattlePage")


class BattlePage:
    """战斗页面处理器"""

    def __init__(self, page: Page):
        self.page = page
        self.results = {}

    def navigate_to_battle_page(self):
        """导航到战斗页面（主界面）"""
        logger.info("导航到战斗页面...")

        try:
            # 检查是否已在战斗页面（通过任务按钮判断）
            if self.page.is_visible("text=任务", timeout=3000):
                logger.info("已在战斗页面")
                return True

            # 点击返回按钮回到主界面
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
                        if self.page.is_visible("text=任务", timeout=3000):
                            logger.info("已返回战斗页面")
                            return True
                except:
                    pass

            logger.warning("无法导航到战斗页面")
            return False

        except Exception as e:
            logger.error(f"导航到战斗页面失败: {e}")
            return False

    def quick_patrol(self):
        """快速巡逻（替代扫荡）"""
        logger.info("快速巡逻...")

        try:
            # 查找巡逻车
            patrol_selectors = [
                "text=快速巡逻",
                "text=巡逻",
                "text=巡逻车",
                ".patrol-btn",
                "[class*='patrol']",
            ]

            sweep_count = 0
            for i in range(3):
                logger.info(f"第 {i+1}/3 次快速巡逻")

                for selector in patrol_selectors:
                    try:
                        if self.page.is_visible(selector, timeout=3000):
                            self.page.click(selector)
                            logger.info(f"已点击快速巡逻: {selector}")
                            time.sleep(2)

                            # 点击确认
                            confirm_selectors = ["text=确认", "text=确定", "text=开始"]
                            for confirm in confirm_selectors:
                                try:
                                    if self.page.is_visible(confirm, timeout=1000):
                                        self.page.click(confirm)
                                        time.sleep(2)
                                        break
                                except:
                                    pass

                            sweep_count += 1
                            break
                    except:
                        pass

                time.sleep(2)

            self.results['快速巡逻'] = f"完成 {sweep_count}/3 次"
            logger.info(f"快速巡逻完成: {sweep_count}/3 次")
            return True

        except Exception as e:
            logger.error(f"快速巡逻失败: {e}")
            self.results['快速巡逻'] = "失败"
            return False

    def team_quick_exit(self):
        """组队秒退"""
        logger.info("组队秒退...")

        try:
            # 查找组队入口（可能在任务列表中）
            team_selectors = [
                "text=组队",
                "text=多人",
                "text=组队副本",
                ".team-btn",
                "[class*='team']",
            ]

            success = False
            for selector in team_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击组队: {selector}")
                        time.sleep(2)

                        # 开始战斗
                        start_selectors = ["text=开始", "text=匹配", "text=挑战"]
                        for start in start_selectors:
                            try:
                                if self.page.is_visible(start, timeout=2000):
                                    self.page.click(start)
                                    time.sleep(3)
                                    break
                            except:
                                pass

                        # 等待5秒后退出
                        time.sleep(5)

                        # 退出
                        exit_selectors = ["text=退出", "text=返回", "text=离开"]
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
                self.results['组队秒退'] = "成功"
                logger.info("组队秒退完成")
            else:
                self.results['组队秒退'] = "跳过（未找到组队入口）"
                logger.info("未找到组队入口，跳过")

            return True

        except Exception as e:
            logger.error(f"组队秒退失败: {e}")
            self.results['组队秒退'] = "失败"
            return False

    def upgrade_equipment(self):
        """升级装备"""
        logger.info("升级装备...")

        try:
            # 查找装备入口
            equip_selectors = [
                "text=装备",
                "text=强化",
                "text=英雄",
                ".equip-btn",
                "[class*='equip']",
                "[class*='hero']",
            ]

            success = False
            for selector in equip_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击装备: {selector}")
                        time.sleep(2)

                        # 查找升级按钮
                        upgrade_selectors = [
                            "text=一键升级",
                            "text=强化",
                            "text=升级",
                            ".upgrade-btn",
                            "[class*='upgrade']",
                            "[class*='enhance']",
                        ]

                        for upgrade in upgrade_selectors:
                            try:
                                if self.page.is_visible(upgrade, timeout=2000):
                                    self.page.click(upgrade)
                                    logger.info("已点击升级")
                                    time.sleep(2)
                                    success = True
                                    break
                            except:
                                pass

                        if success:
                            break

                except:
                    pass

            if success:
                self.results['升级装备'] = "成功"
                logger.info("装备升级完成")
            else:
                self.results['升级装备'] = "跳过（未找到装备入口）"
                logger.info("未找到装备入口，跳过")

            return True

        except Exception as e:
            logger.error(f"升级装备失败: {e}")
            self.results['升级装备'] = "失败"
            return False

    def claim_activity_rewards(self):
        """领取活跃度奖励"""
        logger.info("领取活跃度奖励...")

        try:
            # 点击右上角任务按钮
            task_selectors = [
                "text=任务",
                ".task-btn",
                "[class*='task']",
            ]

            success = False
            for selector in task_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击任务按钮: {selector}")
                        time.sleep(2)

                        # 查找活跃度标签
                        activity_selectors = [
                            "text=活跃度",
                            "text=活跃",
                            ".activity-tab",
                        ]

                        for activity in activity_selectors:
                            try:
                                if self.page.is_visible(activity, timeout=2000):
                                    self.page.click(activity)
                                    logger.info("已切换到活跃度标签")
                                    time.sleep(1)
                                    break
                            except:
                                pass

                        # 查找一键领取按钮
                        claim_selectors = [
                            "text=一键领取",
                            "text=领取奖励",
                            ".claim-all-btn",
                            "[class*='claim']",
                        ]

                        for claim in claim_selectors:
                            try:
                                if self.page.is_visible(claim, timeout=2000):
                                    self.page.click(claim)
                                    logger.info("已点击一键领取")
                                    time.sleep(2)
                                    success = True
                                    break
                            except:
                                pass

                        # 关闭任务面板
                        close_selectors = ["text=关闭", ".close-btn", "[class*='close']"]
                        for close in close_selectors:
                            try:
                                if self.page.is_visible(close, timeout=1000):
                                    self.page.click(close)
                                    time.sleep(1)
                                    break
                            except:
                                pass

                        if success:
                            break

                except:
                    pass

            if success:
                self.results['领取活跃度奖励'] = "成功"
                logger.info("活跃度奖励领取完成")
            else:
                self.results['领取活跃度奖励'] = "跳过（无奖励可领）"
                logger.info("无活跃度奖励可领取")

            return True

        except Exception as e:
            logger.error(f"领取活跃度奖励失败: {e}")
            self.results['领取活跃度奖励'] = "失败"
            return False

    def gift_and_claim_stamina(self):
        """赠送体力与领取体力"""
        logger.info("赠送体力与领取体力...")

        try:
            # 点击右上角好友按钮
            friend_selectors = [
                "text=好友",
                ".friend-btn",
                "[class*='friend']",
            ]

            # 点击好友按钮
            for selector in friend_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击好友按钮: {selector}")
                        time.sleep(2)
                        break
                except:
                    pass

            # 赠送体力
            logger.info("赠送体力...")
            gift_selectors = [
                "text=赠送体力",
                "text=赠送",
                ".gift-btn",
            ]

            for selector in gift_selectors:
                try:
                    if self.page.is_visible(selector, timeout=2000):
                        self.page.click(selector)
                        logger.info(f"已点击赠送体力: {selector}")
                        time.sleep(1)
                        break
                except:
                    pass

            # 领取体力
            logger.info("领取体力...")
            claim_selectors = [
                "text=领取",
                "text=领取体力",
                ".claim-stamina-btn",
            ]

            for selector in claim_selectors:
                try:
                    if self.page.is_visible(selector, timeout=2000):
                        self.page.click(selector)
                        logger.info(f"已点击领取体力: {selector}")
                        time.sleep(1)
                        break
                except:
                    pass

            # 关闭好友面板
            close_selectors = ["text=关闭", ".close-btn"]
            for close in close_selectors:
                try:
                    if self.page.is_visible(close, timeout=1000):
                        self.page.click(close)
                        time.sleep(1)
                        break
                except:
                    pass

            self.results['体力操作'] = "完成"
            logger.info("体力赠送和领取完成")
            return True

        except Exception as e:
            logger.error(f"体力操作失败: {e}")
            self.results['体力操作'] = "失败"
            return False

    def claim_mail_rewards(self):
        """领取邮箱邮件"""
        logger.info("领取邮箱邮件...")

        try:
            # 点击右上角邮箱按钮
            mail_selectors = [
                "text=邮箱",
                "text=邮件",
                ".mail-btn",
                "[class*='mail']",
            ]

            success = False
            for selector in mail_selectors:
                try:
                    if self.page.is_visible(selector, timeout=3000):
                        self.page.click(selector)
                        logger.info(f"已点击邮箱按钮: {selector}")
                        time.sleep(2)

                        # 查找一键领取按钮
                        claim_selectors = [
                            "text=一键领取",
                            "text=全部领取",
                            ".claim-all-btn",
                        ]

                        for claim in claim_selectors:
                            try:
                                if self.page.is_visible(claim, timeout=2000):
                                    self.page.click(claim)
                                    logger.info("已点击一键领取邮件")
                                    time.sleep(2)
                                    success = True
                                    break
                            except:
                                pass

                        # 关闭邮箱面板
                        close_selectors = ["text=关闭", ".close-btn"]
                        for close in close_selectors:
                            try:
                                if self.page.is_visible(close, timeout=1000):
                                    self.page.click(close)
                                    time.sleep(1)
                                    break
                            except:
                                pass

                        if success:
                            break

                except:
                    pass

            if success:
                self.results['领取邮件'] = "成功"
                logger.info("邮件领取完成")
            else:
                self.results['领取邮件'] = "跳过（无邮件）"
                logger.info("无邮件可领取")

            return True

        except Exception as e:
            logger.error(f"领取邮件失败: {e}")
            self.results['领取邮件'] = "失败"
            return False

    def execute(self):
        """执行战斗页面所有任务"""
        logger.info("========== 开始执行战斗页面任务 ==========")

        try:
            # 1. 导航到战斗页面
            if not self.navigate_to_battle_page():
                logger.warning("无法进入战斗页面")
                return False

            # 2. 快速巡逻3次（替代扫荡）
            self.quick_patrol()
            time.sleep(1)

            # 3. 组队秒退
            self.team_quick_exit()
            time.sleep(1)

            # 4. 升级装备
            self.upgrade_equipment()
            time.sleep(1)

            # 5. 领取活跃度奖励
            self.claim_activity_rewards()
            time.sleep(1)

            # 6. 赠送和领取体力
            self.gift_and_claim_stamina()
            time.sleep(1)

            # 7. 领取邮件
            self.claim_mail_rewards()
            time.sleep(1)

            logger.info("========== 战斗页面任务执行完成 ==========")
            return True

        except Exception as e:
            logger.error(f"执行战斗页面任务时出错: {e}", exc_info=True)
            return False

    def get_result_details(self):
        """获取执行结果详情"""
        return self.results
