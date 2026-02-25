"""
登录处理器 - 根据实际游戏界面更新
"""
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
from logger import setup_logger
from selectors import LOGIN_SELECTORS
import time

logger = setup_logger("LoginHandler")


class LoginHandler:
    """登录处理器"""

    def __init__(self, page: Page):
        self.page = page
        self.selectors = LOGIN_SELECTORS

    def navigate_to_game(self, url: str):
        """导航到游戏页面"""
        logger.info(f"正在导航到游戏页面: {url}")
        try:
            self.page.goto(url, wait_until="domcontentloaded", timeout=60000)
            logger.info("页面加载完成")
            return True
        except Exception as e:
            logger.error(f"导航到游戏页面失败: {e}")
            return False

    def wait_for_qr_code(self):
        """
        等待二维码显示
        """
        logger.info("等待二维码显示...")

        try:
            # 等待页面加载
            self.page.wait_for_load_state("networkidle", timeout=30000)
            logger.info("页面网络加载完成")
        except PlaywrightTimeoutError:
            logger.warning("页面网络加载超时，继续执行")

        # 等待一段时间确保二维码加载
        time.sleep(3)

        # 检查页面是否包含二维码相关元素
        # 注意：由于无法直接访问，这里使用通用策略
        logger.info("二维码应该已显示，请准备扫码")

        return True

    def wait_for_login(self, timeout: int = 300000):
        """
        等待用户扫码登录
        通过检测页面变化来判断是否登录成功
        """
        logger.info("等待用户扫码登录...")

        start_time = time.time()

        while time.time() - start_time < timeout / 1000:
            try:
                current_url = self.page.url

                # 方法1：检测页面URL变化
                login_keywords = self.selectors.get("login_url_keywords", [])
                game_keywords = self.selectors.get("game_url_keywords", [])

                if any(keyword in current_url.lower() for keyword in game_keywords):
                    if not any(keyword in current_url.lower() for keyword in login_keywords):
                        logger.info("检测到页面URL变化，可能已登录成功")
                        time.sleep(2)
                        return True

                # 方法2：检测基地界面元素
                login_success_indicators = self.selectors.get("login_success_indicators", [])
                for indicator in login_success_indicators:
                    try:
                        if self.page.is_visible(indicator, timeout=2000):
                            logger.info(f"检测到登录成功标识: {indicator}")
                            time.sleep(1)
                            return True
                    except:
                        pass

                # 方法3：检测关键文字（基地、历练等）
                key_texts = ["基地", "历练", "远征", "军团"]
                for text in key_texts:
                    try:
                        if self.page.is_visible(f"text={text}", timeout=1000):
                            logger.info(f"检测到游戏界面文字: {text}")
                            time.sleep(1)
                            return True
                    except:
                        pass

                time.sleep(2)

            except Exception as e:
                logger.debug(f"检查登录状态时出错: {e}")
                time.sleep(2)

        logger.warning(f"等待登录超时（{timeout/1000}秒）")
        return False

    def verify_login(self):
        """验证是否已成功登录"""
        logger.info("验证登录状态...")

        try:
            self.page.wait_for_load_state("networkidle", timeout=30000)
        except PlaywrightTimeoutError:
            logger.warning("页面网络加载超时")

        # 检查基地界面是否存在
        key_texts = ["基地", "历练", "远征", "军团"]
        found = False

        for text in key_texts:
            try:
                if self.page.is_visible(f"text={text}", timeout=3000):
                    logger.info(f"找到游戏界面元素: {text}")
                    found = True
                    break
            except:
                pass

        if found:
            logger.info("登录验证成功")
            return True
        else:
            logger.warning("未找到游戏界面元素，登录验证失败")
            return False

    def navigate_to_base(self):
        """导航到基地界面"""
        logger.info("导航到基地界面...")

        try:
            # 检查是否已经在基地界面
            if self.page.is_visible("text=基地", timeout=3000):
                logger.info("已在基地界面")
                return True

            # 尝试查找返回按钮回到基地
            back_buttons = [
                "text=返回",
                "text=基地",
                ".back-btn",
                "[class*='back']",
            ]

            for btn in back_buttons:
                try:
                    if self.page.is_visible(btn, timeout=2000):
                        self.page.click(btn)
                        time.sleep(2)
                        if self.page.is_visible("text=基地", timeout=3000):
                            logger.info("已返回基地界面")
                            return True
                except:
                    pass

            logger.warning("无法找到返回基地的方式")
            return False

        except Exception as e:
            logger.error(f"导航到基地界面失败: {e}")
            return False
