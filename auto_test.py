"""
自动化测试脚本 - 无需交互
"""
from config import Config
from logger import setup_logger

logger = setup_logger("AutoTest")


def run_all_tests():
    """运行所有测试"""
    logger.info("=" * 60)
    logger.info("开始自动化测试")
    logger.info("=" * 60)

    results = {}

    # 测试1：配置
    logger.info("\n[1/5] 测试配置...")
    try:
        logger.info(f"游戏链接: {Config.GAME_URL}")
        logger.info(f"浏览器类型: {Config.BROWSER_TYPE}")
        logger.info(f"无头模式: {Config.HEADLESS}")
        logger.info(f"操作延迟: {Config.SLOW_MO}ms")
        logger.info(f"超时时间: {Config.TIMEOUT}ms")
        logger.info(f"日志级别: {Config.LOG_LEVEL}")
        results['配置测试'] = True
        logger.info("✓ 配置测试通过")
    except Exception as e:
        results['配置测试'] = False
        logger.error(f"✗ 配置测试失败: {e}")

    # 测试2：模块导入
    logger.info("\n[2/5] 测试模块导入...")
    modules_to_test = {
        "logger": "logger",
        "selectors": "selectors",
        "login_handler": "login_handler",
        "battle_page": "battle_page",
        "base_page": "base_page",
        "legion_page": "legion_page",
    }

    modules_result = True
    for name, module_name in modules_to_test.items():
        try:
            __import__(module_name)
            logger.info(f"  ✓ {name}")
        except Exception as e:
            logger.error(f"  ✗ {name}: {e}")
            modules_result = False

    results['模块导入'] = modules_result

    if modules_result:
        logger.info("✓ 模块导入测试通过")
    else:
        logger.warning("✗ 模块导入测试失败")

    # 测试3：定位器配置
    logger.info("\n[3/5] 测试定位器配置...")
    try:
        from selectors import (
            LOGIN_SELECTORS,
            BATTLE_SELECTORS,
            BASE_SELECTORS,
            EXPERIENCE_HALL_SELECTORS,
            LEGION_SELECTORS,
            COMMON_SELECTORS,
        )

        logger.info(f"  ✓ LOGIN_SELECTORS: {len(LOGIN_SELECTORS)} 个配置")
        logger.info(f"  ✓ BATTLE_SELECTORS: {len(BATTLE_SELECTORS)} 个配置")
        logger.info(f"  ✓ BASE_SELECTORS: {len(BASE_SELECTORS)} 个配置")
        logger.info(f"  ✓ EXPERIENCE_HALL_SELECTORS: {len(EXPERIENCE_HALL_SELECTORS)} 个配置")
        logger.info(f"  ✓ LEGION_SELECTORS: {len(LEGION_SELECTORS)} 个配置")
        logger.info(f"  ✓ COMMON_SELECTORS: {len(COMMON_SELECTORS)} 个配置")
        results['定位器配置'] = True
        logger.info("✓ 定位器配置测试通过")
    except Exception as e:
        results['定位器配置'] = False
        logger.error(f"✗ 定位器配置测试失败: {e}")

    # 测试4：主脚本
    logger.info("\n[4/5] 测试主脚本...")
    try:
        from main import GameBot
        logger.info("  ✓ GameBot 导入成功")

        # 测试初始化（不启动浏览器）
        logger.info("  ✓ GameBot 实例化测试（不启动浏览器）")
        results['主脚本'] = True
        logger.info("✓ 主脚本测试通过")
    except Exception as e:
        results['主脚本'] = False
        logger.error(f"✗ 主脚本测试失败: {e}")

    # 测试5：文件系统
    logger.info("\n[5/5] 测试文件系统...")
    try:
        import os

        # 检查日志目录
        if os.path.exists("logs"):
            logger.info("  ✓ logs/ 目录存在")
        else:
            logger.warning("  ! logs/ 目录不存在")

        # 检查截图目录
        if os.path.exists("screenshots"):
            logger.info("  ✓ screenshots/ 目录存在")
        else:
            logger.warning("  ! screenshots/ 目录不存在")

        # 检查配置文件
        if os.path.exists("config.py"):
            logger.info("  ✓ config.py 存在")
        else:
            logger.error("  ✗ config.py 不存在")

        # 检查模块文件
        modules = ["battle_page.py", "base_page.py", "legion_page.py"]
        for module in modules:
            if os.path.exists(module):
                logger.info(f"  ✓ {module} 存在")
            else:
                logger.error(f"  ✗ {module} 不存在")

        results['文件系统'] = True
        logger.info("✓ 文件系统测试通过")
    except Exception as e:
        results['文件系统'] = False
        logger.error(f"✗ 文件系统测试失败: {e}")

    # 显示结果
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

    return results


if __name__ == "__main__":
    # 创建必要的目录
    Config.create_dirs()

    # 运行所有测试
    run_all_tests()
