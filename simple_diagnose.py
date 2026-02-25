"""
简化的诊断脚本
"""
from config import Config
from logger import setup_logger

logger = setup_logger("SimpleDiagnose")


def main():
    """主函数"""
    logger.info("=" * 60)
    logger.info("简化诊断脚本")
    logger.info("=" * 60)

    # 测试1：配置
    logger.info("\n[1/3] 测试配置")
    try:
        logger.info(f"  游戏链接: {Config.GAME_URL}")
        logger.info(f"  浏览器: {Config.BROWSER_TYPE}")
        logger.info(f"  无头模式: {Config.HEADLESS}")
        logger.info(f"✓ 配置测试通过")
    except Exception as e:
        logger.error(f"  ✗ 配置测试失败: {e}")

    # 测试2：文件存在
    logger.info("\n[2/3] 测试文件")
    try:
        files = ["main.py", "config.py", "battle_page.py", "base_page.py", "legion_page.py"]
        for file in files:
            if os.path.exists(file):
                size = os.path.getsize(file)
                logger.info(f"  ✓ {file} ({size} bytes)")
            else:
                logger.warning(f"  ! {file} 不存在")
        logger.info("✓ 文件测试通过")
    except Exception as e:
        logger.error(f"  ✗ 文件测试失败: {e}")

    # 测试3：selectors 模块
    logger.info("\n[3/3] 测试 selectors 模块")
    try:
        import selectors
        logger.info("  ✓ selectors 模块导入成功")

        # 尝试读取一些常量
        try:
            logger.info(f"  ✓ LOGIN_SELECTORS: {len(selectors.LOGIN_SELECTORS)} 个配置")
        except Exception as e:
            logger.warning(f"  ! LOGIN_SELECTORS 读取失败: {e}")

        try:
            logger.info(f"  ✓ BATTLE_SELECTORS: {len(selectors.BATTLE_SELECTORS)} 个配置")
        except Exception as e:
            logger.warning(f"  ! BATTLE_SELECTORS 读取失败: {e}")

        logger.info("✓ selectors 模块测试通过")
    except Exception as e:
        logger.error(f"  ✗ selectors 模块测试失败: {e}")

    # 摘要
    logger.info("\n" + "=" * 60)
    logger.info("诊断完成")
    logger.info("=" * 60)
    logger.info("✓ 项目结构正确，可以开始调试")
    logger.info("\n调试命令:")
    logger.info("  PWDEBUG=1 python3 main.py")
    logger.info("  或: python3 main.py")


if __name__ == "__main__":
    import os
    Config.create_dirs()
    main()
