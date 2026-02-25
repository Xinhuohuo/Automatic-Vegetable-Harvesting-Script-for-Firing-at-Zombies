"""
在您的开发环境终端中运行的调试脚本
"""
import subprocess
import sys
import time


def show_menu():
    """显示调试菜单"""
    print("=" * 60)
    print("向僵尸开炮自动化脚本 - 调试向导")
    print("=" * 60)

    print("\n请选择调试方式：")
    print("1. 查看项目信息")
    print("2. 测试Playwright安装")
    print("3. 启动浏览器（在您的终端中手动操作）")
    print("4. 查看定位器配置")
    print("q. 退出")

    choice = input("\n请选择: ").strip()

    return choice


def show_project_info():
    """显示项目信息"""
    import os

    print("\n" + "=" * 60)
    print("项目信息")
    print("=" * 60)

    # 显示文件列表
    print("\n【项目文件】")
    files = [
        "main.py",
        "config.py",
        "selectors.py",
        "battle_page.py",
        "base_page.py",
        "legion_page.py",
        "selectors.py",
    ]

    for file in files:
        if os.path.exists(file):
            size = os.path.getsize(file)
            print(f"  ✓ {file} ({size} bytes)")
        else:
            print(f"  ✗ {file} 不存在")

    # 显示定位器数量
    print("\n【定位器统计】")
    try:
        import selectors
        print(f"  ✓ LOGIN_SELECTORS: {len(selectors.LOGIN_SELECTORS)} 个配置")
        print(f"  ✓ BATTLE_SELECTORS: {len(selectors.BATTLE_SELECTORS)} 个配置")
        print(f"  ✓ BASE_SELECTORS: {len(selectors.BASE_SELECTORS)} 个配置")
        print(f"  ✓ LEGION_SELECTORS: { len(selectors.LEGION_SELECTORS)} 个配置")
        print(f"  ✓ COMMON_SELECTORS: { len(selectors.COMMON_SELECTORS)} 个配置")
        print(f"\n  总计: {len(selectors.LOGIN_SELECTORS) + len(selectors.BATTLE_SELECTORS) + len(selectors.BASE_SELECTORS) + len(selectors.LEGION_SELECTORS) + len(selectors.COMMON_SELECTORS)} 个定位器配置")
    except Exception as e:
        print(f"  ✗ 读取定位器失败: {e}")

    print("\n" + "=" * 60)
    print("浏览器启动命令（在您的终端中执行）")
    print("=" * 60)
    print("\n方式1：使用 chromium")
    print(f"chromium '{Config.GAME_URL}'")
    print("\n方式2：使用 firefox")
    print(f"firefox '{Config.GAME_URL}'")
    print("\n方式3：使用 google-chrome（如果已安装）")
    print(f"google-chrome '{Config.GAME_URL}'")


def test_playwright():
    """测试Playwright安装"""
    print("\n" + "=" * 60)
    print("测试Playwright安装")
    print("=" * 60)

    try:
        import playwright
        print(f"  ✓ Playwright 已安装")
        print(f"  版本: {playwright.__version__}")
    except ImportError:
        print(f"  ✗ Playwright 未安装")
        print("\n请先安装：")
        print("pip3 install playwright")
        print("playwright install chromium")


def show_selectors():
    """显示定位器配置"""
    print("\n" + "=" * 60)
    print("定位器配置")
    print("=" * 60)

    try:
        import selectors

        print("\n【战斗页面定位器（8个）】")
        print("  快速巡逻：")
        print("    - text=快速巡逻")
        print("    - text=巡逻车")
        print("\n  巡逻车：")
        print("    - text=巡逻车")
        print("\n  邮箱：")
        print("    - text=邮箱")
        print("    - text=邮件")
        print("\n  任务按钮：")
        print("    - text=任务")
        print("    - text=活跃度")

        print("\n【基地页面定位器（3个）】")
        print("  历练大厅：")
        print("    - text=历练大厅")
        print("  深渊挑战：")
        print("    - text=深渊挑战")
        print("\n  战场争霸：")
        print("    - text=战场争霸")
        print("  终末危机：")
        print("    - text=终末危机")
        print("\n  元素试炼：")
        print("    - text=元素试炼")
        print("\n  挂机奖励：")
        print("    - text=挂机奖励")
        print("    - text=领取")

        print("\n【军团页面定位器（5个）】")
        print("  军团入口：")
        print("    - text=军团")
        print("\n  异域挑战：")
        print("    - text=异域挑战")
        print("\n  异域奖励：")
        print("    - text=领取奖励")

    except Exception as e:
        print(f"  ✗ 读取定位器失败: {e}")


def show_browser_guide():
    """显示浏览器启动指南"""
    print("\n" + "=" * 60)
    print("浏览器启动指南（在您的终端中执行）")
    print("=" * 60)

    print("\n【步骤1：启动浏览器】")
    print("在您的开发环境终端中执行以下命令之一：")
    print("\n使用 chromium:")
    print(f"  {Config.GAME_URL}'")
    print("\n使用 firefox:")
    print(f"  firefox '{Config.GAME_URL}'")
    print("\n使用 google-chrome（如果已安装）:")
    print(f"  google-chrome '{Config.GAME_URL}'")

    print("\n【步骤2：扫码登录】")
    print("1. 浏览器会打开游戏页面")
    print("2. 使用手机扫描二维码")
    " + "-" * 40)
    print("3. 登录成功后，保持浏览器窗口打开")

    print("\n【步骤3：查看元素】")
    print("1. 在浏览器中按 F12 或 F12+Shift+C 打开开发者工具")
    print("2. 使用元素选择器（Ctrl+Shift+C）选择元素")
    print("3. 查看元素的属性：")
    print("   - 标签名: tagName")
    print("   - 类名： className")
    print("   - ID: id")
    print("   - 文本内容: textContent")

    print("\n【步骤4：测试定位器】")
    print("1. 在开发者工具的Console中执行：")
    print("")
    print("    // 测试文本定位器")
    print("    document.querySelector('text=快速巡逻')")
    print("")
    print("  // 测试CSS选择器")
    print("    document.querySelector('.patrol-btn')")
    print("")
    print("  // 测试ID选择器")
    print("    document.getElementById('quick-patrol')")
    print("")
    print("  // 查看元素属性")
    " + "-" * 40)
    print("    const btn = document.querySelector('.patrol-btn')")
    print("    if (btn) {")
    print("        console.log('标签:', btn.tagName)")
    print("        console.log('类名:', btn.className)")
    print("        console.log('ID:', btn.id)")
    print("        console.log('文本:', btn.textContent)")
    print("    }")

    print("\n【步骤5：更新定位器】")
    print("根据实际页面元素，编辑 selectors.py 中的定位器")
    print("")
    print("1. 使用正确的文本:")
    print("  'text=快速巡逻'")
    print("")
    print("2. 使用正确的CSS选择器：")
    print("  '.patrol-btn'  # 或实际按钮的class名称")
    print("")
    print("3. 如果文本动态生成，使用部分匹配：")
    print("  'text=快速'  # 使用部分文本匹配")

    print("\n【步骤6：验证定位器】")
    print("在开发者工具的Console中执行：")
    print("")
    print("    // 查找所有可点击元素")
    " + "-" * 40)
    print("    const allButtons = document.querySelectorAll('button')")
    print("    allButtons.forEach((btn, index) => {")
    print("      const text = btn.textContent || btn.innerText")
    print("      if (text && (text.includes('巡逻') || text.includes('战斗'))) {")
    print("        console.log(`按钮 ${index}: ${text}`)")
    print("        console.log(`  标签: ${btn.tagName}`)")
        console.log(`  类名: ${btn.className}`)")
        console.log(`  ID: ${btn.id || '无'}`)")
        console.log('---')")
    print("      }")
    print("    })")

    print("\n【步骤7：更新定位器】")
    print("根据浏览器中实际显示的元素，更新 selectors.py：")
    print("")
    print("1. 战斗页面定位器示例：")
    print("")
    print("    BATTLE_SELECTORS = {")
    print("        'quick_patrol': [")
    print("            'text=快速巡逻',")
    print("            'text=巡逻车',")
    print("            '.patrol-btn',")
    print("            '[class*=\"patrol\"]',")
    print("        ],")
    print("    }")

    print("")
    print("2. 基地页面定位器示例：")
    print("")
    print("    EXPERIENCE_HALL_SELECTORS = {")
    print("        'functions': {")
    print("            'abyss_challenge': {")
    print("                'text=深渊挑战',")
    print("                'text=深渊',")
    print("            '},")
    print("        }")
    print("    }")


def main():
    """主函数"""
    while True:
        choice = show_menu()

        if choice == '1':
            show_project_info()
        elif choice == '2':
            test_playwright()
        elif choice == '3':
            show_browser_guide()
        elif choice == '4':
            show_selectors()
        elif choice.lower() == 'q':
            print("\n退出调试工具")
            break
        else:
            print(f"无效的选择: {choice}")
            input("按回车键继续...")

        if choice != 'q':
            input("\n按回车键继续...")


if __name__ == "__main__":
    main()
