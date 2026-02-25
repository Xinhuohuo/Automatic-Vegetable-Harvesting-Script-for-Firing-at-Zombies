"""
快速调试脚本
用于快速测试特定功能
"""
from playwright.sync_api import sync_playwright
from config import Config
from logger import setup_logger
import time

logger = setup_logger("DebugScript")


def debug_login():
    """测试登录流程"""
    logger.info("=" * 60)
    logger.info("测试登录流程")
    logger.info("=" * 60)

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500,  # 更慢，便于观察
            args=['--start-maximized']
        )

        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080}
        )

        page = context.new_page()
        page.set_default_timeout(Config.TIMEOUT)

        try:
            # 打开游戏页面
            logger.info(f"打开游戏页面: {Config.GAME_URL}")
            page.goto(Config.GAME_URL, wait_until="domcontentloaded")

            # 等待页面加载
            page.wait_for_load_state("networkidle", timeout=30000)
            logger.info("页面加载完成")

            # 保存截图
            import os
            os.makedirs("screenshots", exist_ok=True)
            page.screenshot(path="screenshots/debug_login_1.png")
            logger.info("截图已保存: debug_login_1.png")

            # 等待用户扫码
            logger.info("请在30秒内扫码登录...")
            time.sleep(30)

            # 检查登录状态
            current_url = page.url
            logger.info(f"当前URL: {current_url}")

            # 查找关键元素
            key_texts = ["基地", "历练", "任务"]
            for text in key_texts:
                try:
                    if page.is_visible(f"text={text}", timeout=2000):
                        logger.info(f"找到元素: {text}")
                except:
                    pass

            # 保存截图
            page.screenshot(path="screenshots/debug_login_2.png")
            logger.info("截图已保存: debug_login_2.png")

            # 等待用户查看
            input("按回车键关闭浏览器...")

        except Exception as e:
            logger.error(f"调试出错: {e}", exc_info=True)
            page.screenshot(path="screenshots/debug_error.png")

        finally:
            browser.close()


def debug_battle_page():
    """测试战斗页面"""
    logger.info("=" * 60)
    logger.info("测试战斗页面")
    logger.info("=" * 60)

    from battle_page import BattlePage

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )

        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080}
        )

        page = context.new_page()
        page.set_default_timeout(Config.TIMEOUT)

        try:
            # 等待登录
            logger.info("请先手动登录...")
            input("登录完成后按回车键继续...")

            # 测试战斗页面
            battle = BattlePage(page)
            battle.navigate_to_battle_page()

            # 等待用户查看
            input("按回车键继续...")

            # 测试快速巡逻
            battle.quick_patrol()

            # 等待用户查看
            input("按回车键关闭浏览器...")

        except Exception as e:
            logger.error(f"调试出错: {e}", exc_info=True)
            page.screenshot(path="screenshots/debug_error.png")

        finally:
            browser.close()


def debug_battle_page_detailed():
    """详细测试战斗页面"""
    logger.info("=" * 60)
    logger.info("详细测试战斗页面")
    logger.info("=" * 60)

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )

        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080}
        )

        page = context.new_page()
        page.set_default_timeout(Config.TIMEOUT)

        try:
            # 等待登录
            logger.info("请先手动登录...")
            input("登录完成后按回车键继续...")

            # 保存当前页面
            page.screenshot(path="screenshots/debug_battle_1_start.png")

            # 测试：查找任务按钮
            logger.info("测试1: 查找任务按钮")
            task_selectors = [
                "text=任务",
                ".task-btn",
                "[class*='task']",
            ]

            for selector in task_selectors:
                try:
                    if page.is_visible(selector, timeout=2000):
                        logger.info(f"找到任务按钮: {selector}")
                    else:
                        logger.debug(f"未找到: {selector}")
                except:
                    logger.debug(f"错误: {selector}")

            # 测试：查找好友按钮
            logger.info("测试2: 查找好友按钮")
            friend_selectors = [
                "text=好友",
                ".friend-btn",
                "[class*='friend']",
            ]

            for selector in friend_selectors:
                try:
                    if page.is_visible(selector, timeout=2000):
                        logger.info(f"找到好友按钮: {selector}")
                    else:
                        logger.debug(f"未找到: {selector}")
                except:
                    logger.debug(f"错误: {selector}")

            # 测试：查找邮箱按钮
            logger.info("测试3: 查找邮箱按钮")
            mail_selectors = [
                "text=邮箱",
                ".mail-btn",
                "[class*='mail']",
            ]

            for selector in mail_selectors:
                try:
                    if page.is_visible(selector, timeout=2000):
                        logger.info(f"找到邮箱按钮: {selector}")
                    else:
                        logger.debug(f"未找到: {selector}")
                except:
                    logger.debug(f"错误: {selector}")

            # 测试：查找快速巡逻按钮
            logger.info("测试4: 查找快速巡逻按钮")
            patrol_selectors = [
                "text=快速巡逻",
                "text=巡逻",
                "text=巡逻车",
                ".patrol-btn",
                "[class*='patrol']",
            ]

            for selector in patrol_selectors:
                try:
                    if page.is_visible(selector, timeout=2000):
                        logger.info(f"找到快速巡逻按钮: {selector}")
                    else:
                        logger.debug(f"未找到: {selector}")
                except:
                    logger.debug(f"错误: {selector}")

            # 保存页面HTML
            html = page.content()
            with open("debug_page.html", "w", encoding="utf-8") as f:
                f.write(html)
            logger.info("页面HTML已保存到 debug_page.html")

            # 保存截图
            page.screenshot(path="screenshots/debug_battle_2_elements.png")

            # 获取所有按钮
            logger.info("测试5: 获取所有按钮")
            buttons = page.query_selector_all("button")
            logger.info(f"找到 {len(buttons)} 个按钮")

            for i, btn in enumerate(buttons[:20]):  # 只显示前20个
                try:
                    text = btn.text_content()
                    class_name = btn.get_attribute("class")
                    logger.debug(f"按钮 {i+1}: 文本='{text}', class='{class_name}'")
                except:
                    pass

            # 等待用户查看
            input("按回车键关闭浏览器...")

        except Exception as e:
            logger.error(f"调试出错: {e}", exc_info=True)
            page.screenshot(path="screenshots/debug_error.png")

        finally:
            browser.close()


def main():
    """主函数"""
    Config.create_dirs()

    logger.info("=" * 60)
    logger.info("向僵尸开炮自动化脚本 - 调试工具")
    logger.info("=" * 60)

    print("\n请选择调试模式：")
    print("1. 测试登录流程")
    print("2. 测试战斗页面（功能测试）")
    print("3. 测试战斗页面（元素定位）")
    print("q. 退出")

    choice = input("\n请选择: ").strip()

    if choice == '1':
        debug_login()
    elif choice == '2':
        debug_battle_page()
    elif choice == '3':
        debug_battle_page_detailed()
    elif choice.lower() == 'q':
        logger.info("退出调试工具")
    else:
        logger.info("无效的选择")


if __name__ == "__main__":
    main()
