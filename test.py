"""
测试脚本 - 用于测试元素定位
"""
from playwright.sync_api import sync_playwright
from logger import setup_logger

logger = setup_logger("TestScript")


def test_login_page():
    """测试登录页面"""
    logger.info("测试登录页面...")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = context.new_page()

        # 导航到游戏页面
        page.goto("https://www.wanyiwan.top/game/xjskp2060170000353846")

        # 等待页面加载
        page.wait_for_load_state("networkidle", timeout=30000)

        # 截图
        page.screenshot(path="screenshots/test_login_page.png")

        # 打印页面标题和URL
        logger.info(f"页面标题: {page.title()}")
        logger.info(f"当前URL: {page.url}")

        # 等待用户查看
        input("按回车键继续...")

        browser.close()


def test_selectors():
    """测试元素选择器"""
    logger.info("测试元素选择器...")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = context.new_page()

        # 导航到游戏页面
        page.goto("https://www.wanyiwan.top/game/xjskp2060170000353846")
        page.wait_for_load_state("networkidle", timeout=30000)

        # 等待用户扫码登录
        input("请扫码登录，登录成功后按回车键继续...")

        # 打印页面所有文本（用于分析）
        page_text = page.body_text()
        logger.info("页面文本内容:")
        logger.info(page_text[:500] + "...")  # 只打印前500字符

        # 尝试查找一些常见元素
        test_selectors = [
            "text=日常奖励",
            "text=每日奖励",
            "text=环球救援",
            "text=开始",
            "text=战斗",
            ".btn",
            "button",
        ]

        logger.info("测试选择器:")
        for selector in test_selectors:
            try:
                count = page.locator(selector).count()
                if count > 0:
                    logger.info(f"  ✓ {selector}: 找到 {count} 个元素")
                else:
                    logger.debug(f"  ✗ {selector}: 未找到")
            except Exception as e:
                logger.debug(f"  ✗ {selector}: 出错 - {e}")

        # 截图
        page.screenshot(path="screenshots/test_after_login.png")

        # 等待用户查看
        input("按回车键关闭浏览器...")

        browser.close()


if __name__ == "__main__":
    print("请选择测试模式:")
    print("1. 测试登录页面")
    print("2. 测试元素选择器（需要先登录）")
    print()

    choice = input("请输入选项 (1/2): ").strip()

    if choice == "1":
        test_login_page()
    elif choice == "2":
        test_selectors()
    else:
        print("无效的选项")
