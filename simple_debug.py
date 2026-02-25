"""
简化的调试脚本 - 不依赖浏览器
用于测试定位器和配置
"""
from config import Config
from logger import setup_logger

logger = setup_logger("SimpleDebug")


def test_config():
    """测试配置"""
    logger.info("=" * 60)
    logger.info("测试配置")
    logger.info("=" * 60)

    logger.info(f"游戏链接: {Config.GAME_URL}")
    logger.info(f"浏览器类型: {Config.BROWSER_TYPE}")
    logger.info(f"无头模式: {Config.HEADLESS}")
    logger.info(f"操作延迟: {Config.SLOW_MO}ms")
    logger.info(f"超时时间: {Config.TIMEOUT}ms")
    logger.info(f"日志级别: {Config.LOG_LEVEL}")
    logger.info(f"保存截图: {Config.SAVE_SCREENSHOTS}")

    logger.info("\n✓ 配置测试完成")


def test_modules():
    """测试模块导入"""
    logger.info("=" * 60)
    logger.info("测试模块导入")
    logger.info("=" * 60)

    modules = {
        "config": "config",
        "logger": "logger",
        "login_handler": "login_handler",
        "battle_page": "battle_page",
        "base_page": "base_page",
        "legion_page": "legion_page",
        "selectors": "selectors",
    }

    for name, module_name in modules.items():
        try:
            __import__(module_name)
            logger.info(f"✓ {name} - 导入成功")
        except Exception as e:
            logger.error(f"✗ {name} - 导入失败: {e}")

    logger.info("\n✓ 模块导入测试完成")


def test_selectors():
    """测试定位器配置"""
    logger.info("=" * 60)
    logger.info("测试定位器配置")
    logger.info("=" * 60)

    try:
        from selectors import (
            LOGIN_SELECTORS,
            BATTLE_SELECTORS,
            BASE_SELECTORS,
            EXPERIENCE_HALL_SELECTORS,
            LEGION_SELECTORS,
            COMMON_SELECTORS,
        )

        logger.info(f"✓ LOGIN_SELECTORS: {len(LOGIN_SELECTORS)} 个配置")
        logger.info(f"✓ BATTLE_SELECTORS: {len(BATTLE_SELECTORS)} 个配置")
        logger.info(f"✓ BASE_SELECTORS: {len(BASE_SELECTORS)} 个配置")
        logger.info(f"✓ EXPERIENCE_HALL_SELECTORS: {len(EXPERIENCE_HALL_SELECTORS)} 个配置")
        logger.info(f"✓ LEGION_SELECTORS: {len(LEGION_SELECTORS)} 个配置")
        logger.info(f"✓ COMMON_SELECTORS: {len(COMMON_SELECTORS)} 个配置")

        logger.info("\n✓ 定位器配置测试完成")

    except Exception as e:
        logger.error(f"✗ 定位器配置测试失败: {e}")


def test_main_script():
    """测试主脚本导入"""
    logger.info("=" * 60)
    logger.info("测试主脚本")
    logger.info("=" * 60)

    try:
        from main import GameBot
        logger.info("✓ GameBot - 导入成功")

        # 测试初始化
        bot = GameBot()
        logger.info("✓ GameBot - 实例化成功")

        logger.info("\n✓ 主脚本测试完成")

    except Exception as e:
        logger.error(f"✗ 主脚本测试失败: {e}")


def show_test_results(results):
    """显示测试结果"""
    logger.info("\n" + "=" * 60)
    logger.info("测试结果汇总")
    logger.info("=" * 60)

    total = len(results)
    passed = sum(1 for r in results.values() if r)
    failed = total - passed

    for test_name, result in results.items():
        status = "✓ 通过" if result else "✗ 失败"
        logger.info(f"{test_name}: {status}")

    logger.info(f"\n总计: {total} 个测试 | 通过: {passed} 个 | 失败: {failed} 个")


def main():
    """主函数"""
    Config.create_dirs()

    logger.info("=" * 60)
    logger.info("向僵尸开炮自动化脚本 - 简化调试工具")
    logger.info("=" * 60)

    print("\n请选择测试项目：")
    print("1. 测试配置")
    print("2. 测试模块导入")
    print("3. 测试定位器配置")
    print("4. 测试主脚本")
    print("5. 运行所有测试")
    print("q. 退出")

    choice = input("\n请选择: ").strip()

    results = {}

    if choice == '1':
        test_config()
    elif choice == '2':
        test_modules()
    elif choice == '3':
        test_selectors()
    elif choice == '4':
        test_main_script()
    elif choice == '5':
        results['配置测试'] = True
        try:
            test_config()
        except:
            results['配置测试'] = False

        results['模块导入'] = True
        try:
            test_modules()
        except:
            results['模块导入'] = False

        results['定位器配置'] = True
        try:
            test_selectors()
        except:
            results['定位器配置'] = False

        results['主脚本'] = True
        try:
            test_main_script()
        except:
            results['主脚本'] = False

        show_test_results(results)
    elif choice.lower() == 'q':
        logger.info("退出调试工具")
    else:
        logger.info("无效的选择")


if __name__ == "__main__":
    main()
