"""
向僵尸开炮自动化脚本 - 主程序（重构版）
支持模块化任务选择和执行
"""
from playwright.sync_api import sync_playwright
from config import Config
from logger import setup_logger
from login_handler import LoginHandler
from battle_page import BattlePage
from base_page import BasePage
from legion_page import LegionPage
import time

logger = setup_logger("GameBot")


class GameBot:
    """游戏自动化机器人"""

    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None  # 初始化为 None，稍后在 start_browser 中设置
        self.modules = {}
        self.selected_modules = []

    def start_browser(self):
        """启动浏览器"""
        logger.info("启动浏览器...")

        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.launch(
            headless=Config.HEADLESS,
            slow_mo=Config.SLOW_MO,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--no-sandbox',
                '--disable-setuid-sandbox',
            ]
        )

        self.context = self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )

        # 创建页面 - 同步等待
        self.page = self.context.new_page()
        self.page.set_default_timeout(Config.TIMEOUT)

        logger.info("浏览器启动成功")

    def init_modules(self):
        """初始化所有模块"""
        logger.info("初始化模块...")

        # 初始化各个页面模块
        self.modules = {
            '1': {
                'name': '战斗页面',
                'class': BattlePage,
                'description': '每日活跃度任务'
            },
            '2': {
                'name': '基地页面',
                'class': BasePage,
                'description': '任务大厅挑战'
            },
            '3': {
                'name': '军团页面',
                'class': LegionPage,
                'description': '军团日常任务'
            }
        }

        logger.info(f"已初始化 {len(self.modules)} 个模块")
        return self.modules

    def show_module_menu(self):
        """显示模块选择菜单"""
        logger.info("=" * 60)
        logger.info("可用模块列表：")
        logger.info("=" * 60)

        for key, module in self.modules.items():
            logger.info(f"{key}. {module['name']} - {module['description']}")

        logger.info("=" * 60)

    def get_user_input(self):
        """获取用户输入的任务模块"""
        print("\n请输入要执行的任务模块编号（用空格分隔，例如：1 2 3）：")
        print("输入 'all' 执行所有任务")
        print("输入 'q' 退出")
        
        user_input = input("请选择: ").strip()

        if user_input.lower() == 'q':
            return None
        
        if user_input.lower() == 'all':
            self.selected_modules = list(self.modules.keys())
        else:
            # 解析用户输入
            self.selected_modules = user_input.split()

        logger.info(f"用户选择的模块: {self.selected_modules}")
        return self.selected_modules

    def execute_modules(self):
        """执行选定的模块"""
        if not self.selected_modules:
            logger.info("未选择任何模块，退出")
            return

        logger.info("=" * 60)
        logger.info(f"准备执行 {len(self.selected_modules)} 个任务模块")
        logger.info("=" * 60)

        results = {}

        for i, module_key in enumerate(self.selected_modules, 1):
            if module_key not in self.modules:
                logger.warning(f"模块 {module_key} 不存在，跳过")
                continue

            module = self.modules[module_key]
            logger.info(f"\n{'='*60}")
            logger.info(f"执行第 {i}/{len(self.selected_modules)} 个模块: {module['name']}")
            logger.info(f"{'='*60}")

            try:
                # 创建模块实例
                module_instance = module['class'](self.page)
                
                # 执行模块
                result = module_instance.execute()
                
                # 记录结果
                results[module['name']] = {
                    'success': result,
                    'details': module_instance.get_result_details()
                }

                logger.info(f"\n模块 {module['name']} 执行完成")
                logger.info(f"结果: {'成功' if result else '失败'}")

                # 等待一段时间再执行下一个模块
                time.sleep(2)

            except Exception as e:
                logger.error(f"执行模块 {module['name']} 时出错: {e}", exc_info=True)
                results[module['name']] = {
                    'success': False,
                    'error': str(e)
                }

        return results

    def print_summary(self, results):
        """输出执行结果摘要"""
        logger.info("\n" + "=" * 60)
        logger.info("任务执行结果摘要")
        logger.info("=" * 60)

        for module_name, result in results.items():
            status = "✓ 成功" if result['success'] else "✗ 失败"
            logger.info(f"\n{module_name}: {status}")

            if result['success'] and 'details' in result:
                for key, value in result['details'].items():
                    logger.info(f"  - {key}: {value}")
            elif 'error' in result:
                logger.info(f"  - 错误: {result['error']}")

        # 统计
        total = len(results)
        success = sum(1 for r in results.values() if r['success'])
        failed = total - success

        logger.info("\n" + "=" * 60)
        logger.info(f"总计: {total} 个模块 | 成功: {success} 个 | 失败: {failed} 个")
        logger.info("=" * 60)

    def login(self):
        """登录流程"""
        logger.info("开始登录流程...")

        login_handler = LoginHandler(self.page)
        login_handler.navigate_to_game(Config.GAME_URL)
        
        # 保存初始页面截图
        self.save_screenshot("initial_page")

        login_handler.wait_for_qr_code()
        self.save_screenshot("qr_code")

        if not login_handler.wait_for_login(timeout=Config.LOGIN_TIMEOUT):
            logger.error("登录超时，请重试")
            return False

        self.save_screenshot("after_login")

        if not login_handler.verify_login():
            logger.error("登录验证失败")
            return False

        logger.info("登录成功")
        return True

    def save_screenshot(self, name="screenshot"):
        """保存截图"""
        if Config.SAVE_SCREENSHOTS and self.page:
            import os
            os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)
            screenshot_path = f"{Config.SCREENSHOT_DIR}/{name}_{int(time.time() * 1000)}.png"
            try:
                self.page.screenshot(path=screenshot_path)
                logger.debug(f"截图已保存: {screenshot_path}")
            except Exception as e:
                logger.debug(f"保存截图失败: {e}")

    def run(self):
        """运行自动化脚本"""
        logger.info("=" * 60)
        logger.info("向僵尸开炮自动化脚本 v2.0")
        logger.info("=" * 60)

        try:
            # 1. 启动浏览器
            self.start_browser()

            # 2. 登录
            if not self.login():
                return

            # 3. 初始化模块
            self.init_modules()

            # 4. 显示菜单并获取用户输入
            self.show_module_menu()
            user_choice = self.get_user_input()

            if user_choice is None:
                logger.info("用户取消执行")
                return

            # 5. 执行模块
            results = self.execute_modules()

            # 6. 输出结果摘要
            self.print_summary(results)

            # 7. 保存最终截图
            self.save_screenshot("final")

            # 等待一段时间
            logger.info("\n5秒后将关闭浏览器...")
            time.sleep(5)

        except Exception as e:
            logger.error(f"运行出错: {e}", exc_info=True)
            if self.page:
                self.save_screenshot("error")

        finally:
            self.cleanup()

    def cleanup(self):
        """清理资源"""
        logger.info("清理资源...")

        if self.context:
            self.context.close()

        if self.browser:
            self.browser.close()

        if self.playwright:
            self.playwright.stop()

        logger.info("浏览器已关闭")


def main():
    """主函数"""
    # 创建必要的目录
    Config.create_dirs()

    # 运行机器人
    bot = GameBot()
    bot.run()


if __name__ == "__main__":
    main()
